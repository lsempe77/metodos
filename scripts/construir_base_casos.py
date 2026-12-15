#!/usr/bin/env python3
"""Construye una base SQLite consultable desde los CSV validados del catálogo."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.validar_casos import DEFAULT_CATALOG, ROOT, validate_catalog


SCHEMA_VERSION = "1"


class CatalogValidationError(ValueError):
    """Indica que la base no puede construirse porque el catálogo es inválido."""


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Construye casos.sqlite desde el catálogo CSV validado."
    )
    parser.add_argument(
        "--catalog-dir",
        type=Path,
        default=DEFAULT_CATALOG,
        help="Directorio del catálogo (por defecto: casos-investigacion)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Ruta de salida (por defecto: <catalog-dir>/casos.sqlite)",
    )
    return parser.parse_args()


def read_csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return [
            {key: (value or "").strip() for key, value in row.items()}
            for row in csv.DictReader(handle)
        ]


def create_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        PRAGMA foreign_keys = ON;

        CREATE TABLE metadata (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE casos (
            case_id TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            case_class TEXT NOT NULL,
            evidence_status TEXT NOT NULL,
            publication_status TEXT NOT NULL,
            year INTEGER NOT NULL,
            primary_doi TEXT UNIQUE,
            country TEXT NOT NULL,
            region TEXT NOT NULL,
            discipline TEXT NOT NULL,
            summary TEXT NOT NULL,
            teaching_value TEXT NOT NULL,
            naming_basis TEXT NOT NULL,
            include_in_book INTEGER NOT NULL CHECK (include_in_book IN (0, 1)),
            last_verified TEXT NOT NULL
        );

        CREATE TABLE problemas (
            case_id TEXT NOT NULL REFERENCES casos(case_id) ON DELETE CASCADE,
            problem_code TEXT NOT NULL,
            centrality TEXT NOT NULL,
            description TEXT NOT NULL,
            PRIMARY KEY (case_id, problem_code)
        );

        CREATE TABLE fuentes (
            source_id TEXT PRIMARY KEY,
            case_id TEXT NOT NULL REFERENCES casos(case_id) ON DELETE CASCADE,
            source_role TEXT NOT NULL,
            source_type TEXT NOT NULL,
            title TEXT NOT NULL,
            author_or_org TEXT NOT NULL,
            source_date TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            doi TEXT,
            supports TEXT NOT NULL,
            limits TEXT NOT NULL,
            last_checked TEXT NOT NULL
        );

        CREATE TABLE fuentes_descubrimiento (
            source_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            url TEXT NOT NULL UNIQUE,
            source_class TEXT NOT NULL,
            access_mode TEXT NOT NULL,
            bulk_or_api TEXT NOT NULL,
            license_status TEXT NOT NULL,
            evidence_value TEXT NOT NULL,
            safe_use TEXT NOT NULL,
            coverage_limits TEXT NOT NULL,
            last_checked TEXT NOT NULL
        );

        CREATE TABLE taxonomia (
            taxonomy_group TEXT NOT NULL,
            value TEXT NOT NULL,
            definition TEXT NOT NULL,
            PRIMARY KEY (taxonomy_group, value)
        );

        CREATE INDEX idx_casos_class ON casos(case_class);
        CREATE INDEX idx_casos_evidence ON casos(evidence_status);
        CREATE INDEX idx_casos_region ON casos(region);
        CREATE INDEX idx_problemas_code ON problemas(problem_code);
        CREATE INDEX idx_fuentes_case ON fuentes(case_id);
        CREATE INDEX idx_fuentes_role ON fuentes(source_role);

        CREATE VIEW casos_resumen AS
        SELECT
            c.*,
            (
                SELECT group_concat(problem_code, '|')
                FROM (
                    SELECT problem_code
                    FROM problemas
                    WHERE case_id = c.case_id
                    ORDER BY problem_code
                )
            ) AS problem_codes,
            (
                SELECT group_concat(source_role, '|')
                FROM (
                    SELECT DISTINCT source_role
                    FROM fuentes
                    WHERE case_id = c.case_id
                    ORDER BY source_role
                )
            ) AS source_roles,
            (SELECT count(*) FROM fuentes WHERE case_id = c.case_id) AS source_count
        FROM casos AS c;
        """
    )


def populate_database(connection: sqlite3.Connection, catalog: Path) -> None:
    cases = read_csv_rows(catalog / "casos.csv")
    problems = read_csv_rows(catalog / "problemas.csv")
    sources = read_csv_rows(catalog / "fuentes.csv")
    discovery_sources = read_csv_rows(catalog / "fuentes-descubrimiento.csv")
    taxonomy = json.loads((catalog / "taxonomia.json").read_text(encoding="utf-8-sig"))

    generated_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    connection.executemany(
        "INSERT INTO metadata(key, value) VALUES (?, ?)",
        (("schema_version", SCHEMA_VERSION), ("generated_at_utc", generated_at)),
    )
    connection.executemany(
        """
        INSERT INTO casos VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        [
            (
                row["case_id"],
                row["title"],
                row["case_class"],
                row["evidence_status"],
                row["publication_status"],
                int(row["year"]),
                row["primary_doi"] or None,
                row["country"],
                row["region"],
                row["discipline"],
                row["summary"],
                row["teaching_value"],
                row["naming_basis"],
                int(row["include_in_book"] == "true"),
                row["last_verified"],
            )
            for row in cases
        ],
    )
    connection.executemany(
        "INSERT INTO problemas VALUES (?, ?, ?, ?)",
        [
            (
                row["case_id"],
                row["problem_code"],
                row["centrality"],
                row["description"],
            )
            for row in problems
        ],
    )
    connection.executemany(
        "INSERT INTO fuentes VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [
            (
                row["source_id"],
                row["case_id"],
                row["source_role"],
                row["source_type"],
                row["title"],
                row["author_or_org"],
                row["date"],
                row["url"],
                row["doi"] or None,
                row["supports"],
                row["limits"],
                row["last_checked"],
            )
            for row in sources
        ],
    )
    connection.executemany(
        "INSERT INTO fuentes_descubrimiento VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        [tuple(row[key] for key in row) for row in discovery_sources],
    )
    connection.executemany(
        "INSERT INTO taxonomia VALUES (?, ?, ?)",
        [
            (group, value, definition)
            for group, values in taxonomy.items()
            for value, definition in values.items()
        ],
    )


def build_database(catalog: Path, output: Path) -> dict[str, int]:
    catalog = catalog.resolve()
    output = output.resolve()
    metrics, errors = validate_catalog(catalog)
    if errors:
        raise CatalogValidationError("\n".join(errors))

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_suffix(output.suffix + ".tmp")
    temporary.unlink(missing_ok=True)

    connection = sqlite3.connect(temporary)
    try:
        create_schema(connection)
        populate_database(connection, catalog)
        foreign_key_errors = connection.execute("PRAGMA foreign_key_check").fetchall()
        if foreign_key_errors:
            raise sqlite3.IntegrityError(f"Claves foráneas inválidas: {foreign_key_errors}")
        connection.commit()
    except Exception:
        connection.close()
        temporary.unlink(missing_ok=True)
        raise
    else:
        connection.close()

    os.replace(temporary, output)
    return metrics


def main() -> int:
    args = parse_args()
    catalog = args.catalog_dir if args.catalog_dir.is_absolute() else ROOT / args.catalog_dir
    catalog = catalog.resolve()
    output = args.output or catalog / "casos.sqlite"
    if not output.is_absolute():
        output = ROOT / output

    try:
        metrics = build_database(catalog, output)
    except CatalogValidationError as exc:
        print("NO CONSTRUIDA: el catálogo no supera la validación.", file=sys.stderr)
        print(exc, file=sys.stderr)
        return 1
    except (OSError, sqlite3.Error, ValueError) as exc:
        print(f"ERROR: no se pudo construir la base: {exc}", file=sys.stderr)
        return 2

    print(f"Base construida: {output.resolve()}")
    print(
        f"Contenido: {metrics['cases']} casos, {metrics['problems']} problemas y "
        f"{metrics['sources']} fuentes de caso."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())