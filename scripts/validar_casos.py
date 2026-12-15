#!/usr/bin/env python3
"""Valida el catálogo curado de investigación problemática."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "casos-investigacion"
ID_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DOI_PATTERN = re.compile(r"^10\.\d{4,9}/\S+$", flags=re.IGNORECASE)
SOURCE_DATE_PATTERN = re.compile(r"^\d{4}(?:-\d{2}-\d{2})?$")
SENSITIVE_LANGUAGE = re.compile(
    r"\b(?:fraude|fraudulento|fabric(?:ó|aron|ación|ado|ados)|plagio|mala conducta)\b",
    flags=re.IGNORECASE,
)

SCHEMAS = {
    "casos.csv": (
        "case_id",
        "title",
        "case_class",
        "evidence_status",
        "publication_status",
        "year",
        "primary_doi",
        "country",
        "region",
        "discipline",
        "summary",
        "teaching_value",
        "naming_basis",
        "include_in_book",
        "last_verified",
    ),
    "problemas.csv": ("case_id", "problem_code", "centrality", "description"),
    "fuentes.csv": (
        "source_id",
        "case_id",
        "source_role",
        "source_type",
        "title",
        "author_or_org",
        "date",
        "url",
        "doi",
        "supports",
        "limits",
        "last_checked",
    ),
    "fuentes-descubrimiento.csv": (
        "source_id",
        "name",
        "url",
        "source_class",
        "access_mode",
        "bulk_or_api",
        "license_status",
        "evidence_value",
        "safe_use",
        "coverage_limits",
        "last_checked",
    ),
}

OPTIONAL_FIELDS = {
    "casos.csv": {"primary_doi"},
    "fuentes.csv": {"doi"},
}

CONTROLLED_FIELDS = {
    "case_class": "case_class",
    "evidence_status": "evidence_status",
    "publication_status": "publication_status",
    "source_role": "source_role",
    "source_type": "source_type",
    "problem_code": "problem_code",
    "naming_basis": "naming_basis",
    "centrality": "centrality",
}

EVIDENCE_SOURCE_REQUIREMENTS = {
    "official_finding": ({"official_finding"},),
    "editorial_action": ({"official_notice"},),
    "documented_controversy": (
        {"primary_research"},
        {"author_or_institution_response"},
        {
            "expert_critique",
            "independent_reanalysis",
            "specialist_journalism",
            "community_context",
        },
    ),
    "published_critique": (
        {"primary_research"},
        {"expert_critique", "independent_reanalysis"},
    ),
    "declared_hoax": ({"hoax_documentation"},),
    "replication_evidence": ({"primary_research"}, {"independent_reanalysis"}),
}

CLASS_EVIDENCE_RULES = {
    "methodological_failure": {"published_critique", "replication_evidence"},
    "ethical_controversy": {"documented_controversy"},
    "retracted_research": {"editorial_action", "official_finding"},
    "adjudicated_ethics_breach": {"official_finding"},
    "declared_hoax_or_sting": {"declared_hoax"},
    "adjudicated_misconduct": {"official_finding"},
    "replication_failure": {"replication_evidence"},
    "editorial_system_failure": {
        "editorial_action",
        "official_finding",
        "declared_hoax",
    },
    "paper_mill_or_generated_paper": {"editorial_action", "official_finding"},
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Valida estructura, procedencia y lenguaje del catálogo de casos."
    )
    parser.add_argument(
        "--catalog-dir",
        type=Path,
        default=DEFAULT_CATALOG,
        help="Directorio del catálogo (por defecto: casos-investigacion)",
    )
    return parser.parse_args()


def valid_https_url(value: str) -> bool:
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def valid_iso_date(value: str) -> bool:
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def valid_source_date(value: str) -> bool:
    if not SOURCE_DATE_PATTERN.fullmatch(value):
        return False
    return len(value) == 4 or valid_iso_date(value)


def load_taxonomy(path: Path, errors: list[str]) -> dict[str, dict[str, str]]:
    if not path.exists():
        errors.append(f"Falta {path.name}.")
        return {}
    try:
        raw = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        errors.append(f"No se pudo leer {path.name}: {exc}.")
        return {}

    if not isinstance(raw, dict):
        errors.append(f"{path.name} debe contener un objeto JSON.")
        return {}

    taxonomy: dict[str, dict[str, str]] = {}
    for group, values in raw.items():
        if not isinstance(values, dict) or not values:
            errors.append(f"Taxonomía {group}: debe ser un objeto no vacío.")
            continue
        if any(not isinstance(key, str) or not isinstance(description, str) or not description.strip()
               for key, description in values.items()):
            errors.append(f"Taxonomía {group}: claves y definiciones deben ser texto no vacío.")
            continue
        taxonomy[group] = values
    return taxonomy


def load_csv_table(
    path: Path, expected_headers: tuple[str, ...], errors: list[str]
) -> list[dict[str, str]]:
    if not path.exists():
        errors.append(f"Falta {path.name}.")
        return []

    try:
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            actual_headers = tuple(reader.fieldnames or ())
            if actual_headers != expected_headers:
                errors.append(
                    f"{path.name}: columnas esperadas {expected_headers}; encontradas {actual_headers}."
                )
            rows: list[dict[str, str]] = []
            for row_number, row in enumerate(reader, start=2):
                if None in row:
                    errors.append(f"{path.name}, fila {row_number}: sobran columnas.")
                cleaned = {
                    header: (row.get(header) or "").strip() for header in expected_headers
                }
                cleaned["_row"] = str(row_number)
                rows.append(cleaned)
            return rows
    except (OSError, csv.Error) as exc:
        errors.append(f"No se pudo leer {path.name}: {exc}.")
        return []


def require_fields(
    filename: str,
    rows: list[dict[str, str]],
    headers: tuple[str, ...],
    errors: list[str],
) -> None:
    optional = OPTIONAL_FIELDS.get(filename, set())
    required = set(headers) - optional
    for row in rows:
        missing = sorted(field for field in required if not row[field])
        if missing:
            errors.append(
                f"{filename}, fila {row['_row']}: faltan {', '.join(missing)}."
            )


def duplicate_values(
    filename: str,
    rows: list[dict[str, str]],
    field: str,
    errors: list[str],
) -> None:
    counts = Counter(row[field].casefold() for row in rows if row[field])
    for value, count in sorted(counts.items()):
        if count > 1:
            errors.append(f"{filename}: {field} duplicado: {value} ({count} veces).")


def check_controlled_value(
    filename: str,
    row: dict[str, str],
    field: str,
    taxonomy: dict[str, dict[str, str]],
    errors: list[str],
) -> None:
    group = CONTROLLED_FIELDS[field]
    allowed = taxonomy.get(group, {})
    value = row[field]
    if value and value not in allowed:
        errors.append(
            f"{filename}, fila {row['_row']}: {field}={value!r} no figura en taxonomia.json."
        )


def validate_cases(
    rows: list[dict[str, str]],
    taxonomy: dict[str, dict[str, str]],
    errors: list[str],
) -> dict[str, dict[str, str]]:
    duplicate_values("casos.csv", rows, "case_id", errors)
    duplicate_values("casos.csv", rows, "primary_doi", errors)
    cases: dict[str, dict[str, str]] = {}

    for row in rows:
        case_id = row["case_id"]
        if case_id and not ID_PATTERN.fullmatch(case_id):
            errors.append(f"casos.csv, fila {row['_row']}: case_id no es un slug válido.")
        if case_id:
            cases[case_id] = row

        for field in (
            "case_class",
            "evidence_status",
            "publication_status",
            "naming_basis",
        ):
            check_controlled_value("casos.csv", row, field, taxonomy, errors)

        if row["evidence_status"] in {
            "allegation",
            "unresolved_allegation",
            "pending_investigation",
        }:
            errors.append(
                f"casos.csv, fila {row['_row']}: las acusaciones no resueltas no son publicables."
            )

        try:
            year = int(row["year"])
            if not 1800 <= year <= 2100:
                raise ValueError
        except ValueError:
            errors.append(f"casos.csv, fila {row['_row']}: year no es un año válido.")

        if row["primary_doi"] and not DOI_PATTERN.fullmatch(row["primary_doi"]):
            errors.append(f"casos.csv, fila {row['_row']}: primary_doi no es válido.")
        if row["include_in_book"] not in {"true", "false"}:
            errors.append(
                f"casos.csv, fila {row['_row']}: include_in_book debe ser true o false."
            )
        if row["last_verified"] and not valid_iso_date(row["last_verified"]):
            errors.append(
                f"casos.csv, fila {row['_row']}: last_verified debe usar YYYY-MM-DD."
            )
        if row["summary"] and len(row["summary"]) < 80:
            errors.append(f"casos.csv, fila {row['_row']}: summary es demasiado breve.")
        if row["teaching_value"] and len(row["teaching_value"]) < 60:
            errors.append(
                f"casos.csv, fila {row['_row']}: teaching_value es demasiado breve."
            )

        allowed_evidence = CLASS_EVIDENCE_RULES.get(row["case_class"], set())
        if allowed_evidence and row["evidence_status"] not in allowed_evidence:
            errors.append(
                f"casos.csv, fila {row['_row']}: {row['case_class']} no admite "
                f"evidence_status={row['evidence_status']}."
            )
        if row["case_class"] == "retracted_research" and row["publication_status"] != "retracted":
            errors.append(
                f"casos.csv, fila {row['_row']}: un retracted_research debe figurar como retracted."
            )
        if row["naming_basis"] == "official_attribution" and row["evidence_status"] != "official_finding":
            errors.append(
                f"casos.csv, fila {row['_row']}: official_attribution exige official_finding."
            )
        if SENSITIVE_LANGUAGE.search(row["summary"] + " " + row["teaching_value"]):
            if row["evidence_status"] not in {"official_finding", "editorial_action"}:
                errors.append(
                    f"casos.csv, fila {row['_row']}: lenguaje de mala conducta sin resultado oficial o acción editorial."
                )
    return cases


def validate_problems(
    rows: list[dict[str, str]],
    cases: dict[str, dict[str, str]],
    taxonomy: dict[str, dict[str, str]],
    errors: list[str],
) -> dict[str, set[str]]:
    seen: set[tuple[str, str]] = set()
    problems_by_case: dict[str, set[str]] = defaultdict(set)
    for row in rows:
        key = (row["case_id"], row["problem_code"])
        if key in seen:
            errors.append(
                f"problemas.csv, fila {row['_row']}: relación duplicada {key[0]}/{key[1]}."
            )
        seen.add(key)
        if row["case_id"] and row["case_id"] not in cases:
            errors.append(
                f"problemas.csv, fila {row['_row']}: case_id huérfano {row['case_id']}."
            )
        for field in ("problem_code", "centrality"):
            check_controlled_value("problemas.csv", row, field, taxonomy, errors)
        if row["description"] and len(row["description"]) < 40:
            errors.append(
                f"problemas.csv, fila {row['_row']}: description es demasiado breve."
            )
        if row["case_id"] and row["problem_code"]:
            problems_by_case[row["case_id"]].add(row["problem_code"])
    return problems_by_case


def validate_sources(
    rows: list[dict[str, str]],
    cases: dict[str, dict[str, str]],
    taxonomy: dict[str, dict[str, str]],
    errors: list[str],
) -> dict[str, set[str]]:
    duplicate_values("fuentes.csv", rows, "source_id", errors)
    duplicate_values("fuentes.csv", rows, "url", errors)
    source_roles_by_case: dict[str, set[str]] = defaultdict(set)
    doi_cases: dict[str, set[str]] = defaultdict(set)

    for row in rows:
        if row["source_id"] and not ID_PATTERN.fullmatch(row["source_id"]):
            errors.append(
                f"fuentes.csv, fila {row['_row']}: source_id no es un slug válido."
            )
        if row["case_id"] and row["case_id"] not in cases:
            errors.append(
                f"fuentes.csv, fila {row['_row']}: case_id huérfano {row['case_id']}."
            )
        for field in ("source_role", "source_type"):
            check_controlled_value("fuentes.csv", row, field, taxonomy, errors)
        if row["date"] and not valid_source_date(row["date"]):
            errors.append(
                f"fuentes.csv, fila {row['_row']}: date debe usar YYYY o YYYY-MM-DD."
            )
        if row["url"] and not valid_https_url(row["url"]):
            errors.append(f"fuentes.csv, fila {row['_row']}: url debe ser HTTPS.")
        if row["doi"]:
            if not DOI_PATTERN.fullmatch(row["doi"]):
                errors.append(f"fuentes.csv, fila {row['_row']}: doi no es válido.")
            doi_cases[row["doi"].casefold()].add(row["case_id"])
        if row["last_checked"] and not valid_iso_date(row["last_checked"]):
            errors.append(
                f"fuentes.csv, fila {row['_row']}: last_checked debe usar YYYY-MM-DD."
            )
        for field in ("supports", "limits"):
            if row[field] and len(row[field]) < 40:
                errors.append(
                    f"fuentes.csv, fila {row['_row']}: {field} es demasiado breve."
                )
        if row["case_id"] and row["source_role"]:
            source_roles_by_case[row["case_id"]].add(row["source_role"])

    for doi, linked_cases in sorted(doi_cases.items()):
        if len(linked_cases) > 1:
            errors.append(
                f"fuentes.csv: DOI {doi} está vinculado a varios casos: "
                + ", ".join(sorted(linked_cases))
                + "."
            )
    return source_roles_by_case


def validate_discovery_sources(
    rows: list[dict[str, str]],
    case_sources: list[dict[str, str]],
    errors: list[str],
) -> None:
    duplicate_values("fuentes-descubrimiento.csv", rows, "source_id", errors)
    duplicate_values("fuentes-descubrimiento.csv", rows, "url", errors)
    case_source_ids = {row["source_id"] for row in case_sources}
    for row in rows:
        if row["source_id"] and not ID_PATTERN.fullmatch(row["source_id"]):
            errors.append(
                f"fuentes-descubrimiento.csv, fila {row['_row']}: source_id no es un slug válido."
            )
        if row["source_id"] in case_source_ids:
            errors.append(
                f"source_id {row['source_id']} se repite entre fuentes y fuentes de descubrimiento."
            )
        if row["url"] and not valid_https_url(row["url"]):
            errors.append(
                f"fuentes-descubrimiento.csv, fila {row['_row']}: url debe ser HTTPS."
            )
        if row["last_checked"] and not valid_iso_date(row["last_checked"]):
            errors.append(
                f"fuentes-descubrimiento.csv, fila {row['_row']}: last_checked debe usar YYYY-MM-DD."
            )


def validate_case_evidence(
    cases: dict[str, dict[str, str]],
    problems_by_case: dict[str, set[str]],
    source_roles_by_case: dict[str, set[str]],
    source_rows: list[dict[str, str]],
    errors: list[str],
) -> None:
    source_count = Counter(row["case_id"] for row in source_rows if row["case_id"])
    primary_dois_by_case: dict[str, set[str]] = defaultdict(set)
    for row in source_rows:
        if row["source_role"] == "primary_research" and row["doi"]:
            primary_dois_by_case[row["case_id"]].add(row["doi"].casefold())

    for case_id, case in cases.items():
        if not problems_by_case.get(case_id):
            errors.append(f"{case_id}: no tiene problemas documentados.")
        if source_count[case_id] < 2:
            errors.append(f"{case_id}: tiene {source_count[case_id]} fuentes; mínimo exigido: 2.")

        roles = source_roles_by_case.get(case_id, set())
        requirements = EVIDENCE_SOURCE_REQUIREMENTS.get(case["evidence_status"], ())
        for alternatives in requirements:
            if roles.isdisjoint(alternatives):
                errors.append(
                    f"{case_id}: evidence_status={case['evidence_status']} exige una fuente "
                    f"con rol entre {', '.join(sorted(alternatives))}."
                )
        if case["publication_status"] == "retracted" and "official_notice" not in roles:
            errors.append(f"{case_id}: publication_status=retracted exige official_notice.")
        if case["naming_basis"] == "official_attribution" and "official_finding" not in roles:
            errors.append(f"{case_id}: official_attribution exige una fuente official_finding.")
        if (
            case["primary_doi"]
            and case["primary_doi"].casefold() not in primary_dois_by_case.get(case_id, set())
        ):
            errors.append(
                f"{case_id}: primary_doi no corresponde a una fuente primary_research del caso."
            )

        problems = problems_by_case.get(case_id, set())
        if (
            "invalid_or_fabricated_data" in problems
            and case["evidence_status"] != "official_finding"
            and "unclear_responsibility" not in problems
        ):
            errors.append(
                f"{case_id}: datos inválidos sin adjudicación oficial requieren unclear_responsibility."
            )


def validate_catalog(catalog: Path) -> tuple[dict[str, int], list[str]]:
    errors: list[str] = []
    if not catalog.is_dir():
        return {}, [f"No existe el directorio {catalog}."]

    taxonomy = load_taxonomy(catalog / "taxonomia.json", errors)
    for group in CONTROLLED_FIELDS.values():
        if group not in taxonomy:
            errors.append(f"taxonomia.json: falta el vocabulario {group}.")

    tables = {
        filename: load_csv_table(catalog / filename, headers, errors)
        for filename, headers in SCHEMAS.items()
    }
    for filename, headers in SCHEMAS.items():
        require_fields(filename, tables[filename], headers, errors)

    cases = validate_cases(tables["casos.csv"], taxonomy, errors)
    problems_by_case = validate_problems(
        tables["problemas.csv"], cases, taxonomy, errors
    )
    source_roles_by_case = validate_sources(
        tables["fuentes.csv"], cases, taxonomy, errors
    )
    validate_discovery_sources(
        tables["fuentes-descubrimiento.csv"], tables["fuentes.csv"], errors
    )
    validate_case_evidence(
        cases,
        problems_by_case,
        source_roles_by_case,
        tables["fuentes.csv"],
        errors,
    )

    metrics = {
        "cases": len(tables["casos.csv"]),
        "problems": len(tables["problemas.csv"]),
        "sources": len(tables["fuentes.csv"]),
        "discovery_sources": len(tables["fuentes-descubrimiento.csv"]),
    }
    return metrics, errors


def main() -> int:
    args = parse_args()
    catalog = args.catalog_dir if args.catalog_dir.is_absolute() else ROOT / args.catalog_dir
    catalog = catalog.resolve()
    if not catalog.is_dir():
        print(f"ERROR: no existe el directorio {catalog}", file=sys.stderr)
        return 2

    metrics, errors = validate_catalog(catalog)

    print(f"Catálogo: {catalog.relative_to(ROOT) if catalog.is_relative_to(ROOT) else catalog}")
    print(
        "Métricas: "
        f"{metrics['cases']} casos; "
        f"{metrics['problems']} problemas; "
        f"{metrics['sources']} fuentes de caso; "
        f"{metrics['discovery_sources']} fuentes de descubrimiento."
    )

    if errors:
        print("\nNO APROBADO")
        for error in errors:
            print(f"- {error}")
        print("\nCorrige el catálogo y vuelve a ejecutar este comando.")
        return 1

    print("\nAPROBADO: estructura y reglas de procedencia consistentes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())