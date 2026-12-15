#!/usr/bin/env python3
"""Valida la puerta editorial cuantificable de un capítulo Quarto."""

from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "PLAN-EDITORIAL.md"
QUARTO_CONFIG = ROOT / "_quarto.yml"
BIBLIOGRAPHIES = (ROOT / "book.bib", ROOT / "packages.bib")
VERIFICATION_COLUMNS = {
    "capitulo",
    "clave",
    "tipo_fuente",
    "url_verificacion",
    "fecha_verificacion",
    "ubicacion_evidencia",
    "afirmacion_respaldada",
    "limites",
}
EXAMPLE_KINDS = {
    "latam-real",
    "latam-hipotetico",
    "canonico",
    "general",
}
CROSSREF_PREFIXES = ("sec-", "fig-", "tbl-", "eq-", "lst-")


@dataclass(frozen=True)
class Standard:
    name: str
    references: int
    examples: int
    latin_american_examples: int


def standard_for(target_words: int) -> Standard:
    if target_words <= 3500:
        return Standard("introductorio", 8, 3, 2)
    if target_words <= 4500:
        return Standard("estándar", 12, 5, 3)
    if target_words <= 5500:
        return Standard("técnico central", 16, 7, 4)
    return Standard("evaluación de impacto", 20, 7, 4)


def without_html_comments(text: str) -> str:
    return re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)


def count_words(text: str) -> int:
    clean = without_html_comments(text)
    clean = re.sub(r"(?m)^\s*(?:#\||%%\|).*$", "", clean)
    clean = re.sub(r"https?://\S+", "", clean)
    clean = re.sub(r"(?<!\w)@[A-Za-z][A-Za-z0-9_:.-]*", "", clean)
    clean = re.sub(r"\{[#.][^}]+\}", "", clean)
    clean = re.sub(r"(?m)^\s*```.*$", "", clean)
    return len(re.findall(r"[^\W_]+(?:['’\-][^\W_]+)*", clean, flags=re.UNICODE))


def book_chapters() -> list[str]:
    text = QUARTO_CONFIG.read_text(encoding="utf-8")
    return re.findall(r"(?m)^\s*-\s+([0-9]{2}-[0-9]{2}-[^\s]+\.qmd)\s*$", text)


def chapter_targets() -> dict[int, int]:
    targets: dict[int, int] = {}
    chapter_count = len(book_chapters())
    text = PLAN.read_text(encoding="utf-8")
    for match in re.finditer(r"(?m)^\|\s*(\d+)\s*\|.*\|\s*([0-9]+(?:\.[0-9]{3})?)\s*\|\s*$", text):
        chapter = int(match.group(1))
        if 1 <= chapter <= chapter_count:
            targets[chapter] = int(match.group(2).replace(".", ""))
    return targets


def bibliography_key_locations(paths: tuple[Path, ...] = BIBLIOGRAPHIES) -> dict[str, list[str]]:
    locations: dict[str, list[str]] = {}
    for path in paths:
        text = path.read_text(encoding="utf-8-sig")
        for match in re.finditer(r"(?m)^@[A-Za-z]+\s*\{\s*([^,\s]+)\s*,", text):
            line = text.count("\n", 0, match.start()) + 1
            locations.setdefault(match.group(1), []).append(f"{path.name}:{line}")
    return locations


def citation_keys(text: str) -> set[str]:
    clean = without_html_comments(text)
    candidates = set(re.findall(r"(?<![\w])@([A-Za-z][A-Za-z0-9_:.-]*)", clean))
    return {key for key in candidates if not key.startswith(CROSSREF_PREFIXES)}


def source_verification_rows(round_number: int) -> tuple[Path, list[dict[str, str]], list[str]]:
    path = ROOT / "verificacion-fuentes" / f"ronda-{round_number:02d}.csv"
    errors: list[str] = []
    if not path.exists():
        return path, [], [f"Falta el registro de fuentes {path.relative_to(ROOT)}."]

    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        missing_headers = VERIFICATION_COLUMNS - headers
        if missing_headers:
            errors.append(
                "El registro de fuentes no contiene estas columnas: "
                + ", ".join(sorted(missing_headers))
                + "."
            )
        rows = [{key: (value or "").strip() for key, value in row.items()} for row in reader]
    return path, rows, errors


def verified_keys_for_chapter(
    rows: list[dict[str, str]], chapter_name: str, known_keys: set[str]
) -> tuple[set[str], list[str]]:
    verified: set[str] = set()
    errors: list[str] = []
    for row_number, row in enumerate(rows, start=2):
        if row.get("capitulo") != chapter_name:
            continue
        missing = [column for column in VERIFICATION_COLUMNS if not row.get(column)]
        if missing:
            errors.append(
                f"Registro de fuentes, fila {row_number}: faltan "
                + ", ".join(sorted(missing))
                + "."
            )
            continue
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["fecha_verificacion"]):
            errors.append(
                f"Registro de fuentes, fila {row_number}: fecha_verificacion debe usar YYYY-MM-DD."
            )
            continue
        if not row["url_verificacion"].startswith("https://"):
            errors.append(
                f"Registro de fuentes, fila {row_number}: url_verificacion debe ser HTTPS."
            )
            continue
        if row["clave"] not in known_keys:
            errors.append(
                f"Registro de fuentes, fila {row_number}: la clave {row['clave']} no existe en la bibliografía."
            )
            continue
        if row["clave"] in verified:
            errors.append(
                f"Registro de fuentes, fila {row_number}: la clave {row['clave']} está duplicada para {chapter_name}."
            )
            continue
        verified.add(row["clave"])
    return verified, errors


def example_markers(text: str) -> tuple[list[tuple[str, str]], list[str]]:
    marker_pattern = re.compile(
        r"<!--\s*ejemplo:\s*([a-z-]+)\s*\|\s*([^>]+?)\s*-->",
        flags=re.IGNORECASE,
    )
    markers = [(kind.lower(), description.strip()) for kind, description in marker_pattern.findall(text)]
    errors: list[str] = []
    raw_marker_count = len(re.findall(r"<!--\s*ejemplo:", text, flags=re.IGNORECASE))
    if raw_marker_count != len(markers):
        errors.append("Hay marcadores de ejemplo mal formados.")
    invalid = sorted({kind for kind, _ in markers if kind not in EXAMPLE_KINDS})
    if invalid:
        errors.append("Tipos de ejemplo no permitidos: " + ", ".join(invalid) + ".")
    descriptions = [description.casefold() for _, description in markers]
    if len(descriptions) != len(set(descriptions)):
        errors.append("Hay descripciones de ejemplo duplicadas.")
    return markers, errors


def figure_labels(text: str) -> tuple[set[str], list[str]]:
    labels: set[str] = set()
    errors: list[str] = []

    for block in re.findall(r"```[^\n]*\n.*?```", text, flags=re.DOTALL):
        label_match = re.search(
            r"(?m)^\s*(?:#\||%%\|)\s*label:\s*(fig-[A-Za-z0-9_-]+)\s*$",
            block,
        )
        if not label_match:
            continue
        label = label_match.group(1)
        labels.add(label)
        if not re.search(r"(?m)^\s*(?:#\||%%\|)\s*fig-cap:\s*\S", block):
            errors.append(f"La figura {label} no tiene fig-cap.")
        if not re.search(r"(?m)^\s*(?:#\||%%\|)\s*fig-alt:\s*\S", block):
            errors.append(f"La figura {label} no tiene fig-alt.")

    image_pattern = re.compile(
        r"!\[([^\]]+)\]\([^)]+\)\{([^}]*)#(fig-[A-Za-z0-9_-]+)([^}]*)\}"
    )
    for caption, before, label, after in image_pattern.findall(text):
        labels.add(label)
        attributes = before + after
        if not caption.strip():
            errors.append(f"La figura {label} no tiene leyenda.")
        if not re.search(r"fig-alt\s*=\s*[\"'][^\"']+[\"']", attributes):
            errors.append(f"La figura {label} no tiene fig-alt.")

    declared = set(re.findall(r"\{#(fig-[A-Za-z0-9_-]+)", text))
    unparsed = declared - labels
    for label in sorted(unparsed):
        errors.append(f"No se pudo comprobar leyenda y texto alternativo de {label}.")
    labels.update(declared)
    return labels, errors


def table_labels(text: str) -> tuple[set[str], list[str]]:
    labels = set(re.findall(r"\{#(tbl-[A-Za-z0-9_-]+)\}", text))
    errors: list[str] = []
    for label in sorted(labels):
        caption_pattern = rf"(?m)^:\s*\S.*\{{#{re.escape(label)}\}}\s*$"
        if not re.search(caption_pattern, text):
            errors.append(f"La tabla {label} no tiene una leyenda en formato ': Leyenda {{#{label}}}'.")

    for block in re.findall(r"```[^\n]*\n.*?```", text, flags=re.DOTALL):
        label_match = re.search(
            r"(?m)^\s*#\|\s*label:\s*(tbl-[A-Za-z0-9_-]+)\s*$",
            block,
        )
        if not label_match:
            continue
        label = label_match.group(1)
        labels.add(label)
        if not re.search(r"(?m)^\s*#\|\s*tbl-cap:\s*\S", block):
            errors.append(f"La tabla {label} no tiene tbl-cap.")
    return labels, errors


def callout_metrics(text: str) -> tuple[list[str], bool, list[str]]:
    matches = list(
        re.finditer(
            r"(?m)^:::\s*\{\.callout-(note|important|warning|tip)\}\s*$",
            text,
        )
    )
    kinds = [match.group(1) for match in matches]
    errors: list[str] = []
    exercise_ok = False
    if matches:
        last = matches[-1]
        snippet = text[last.end() : last.end() + 300]
        exercise_ok = last.group(1) == "tip" and bool(
            re.search(r"(?mi)^##\s+Ejercicio(?:\s+práctico)?\s*$", snippet)
        )
    if not exercise_ok:
        errors.append("El último callout debe ser un .callout-tip titulado 'Ejercicio'.")
    return kinds, exercise_ok, errors


def add_minimum_error(errors: list[str], label: str, actual: int, minimum: int) -> None:
    if actual < minimum:
        errors.append(f"{label}: {actual}; mínimo exigido: {minimum}.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Valida un capítulo contra la puerta editorial del libro."
    )
    parser.add_argument("chapter", type=Path, help="Ruta al archivo .qmd del capítulo")
    parser.add_argument("--ronda", type=int, required=True, help="Número de ronda editorial")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    chapter_path = args.chapter if args.chapter.is_absolute() else ROOT / args.chapter
    chapter_path = chapter_path.resolve()
    errors: list[str] = []

    if not chapter_path.exists() or chapter_path.suffix.lower() != ".qmd":
        print(f"ERROR: no existe un capítulo QMD en {chapter_path}", file=sys.stderr)
        return 2

    try:
        relative_name = chapter_path.relative_to(ROOT).as_posix()
    except ValueError:
        print("ERROR: el capítulo debe estar dentro del repositorio.", file=sys.stderr)
        return 2

    chapters = book_chapters()
    if relative_name not in chapters:
        print(f"ERROR: {relative_name} no figura como capítulo en _quarto.yml.", file=sys.stderr)
        return 2

    chapter_number = chapters.index(relative_name) + 1
    targets = chapter_targets()
    if chapter_number not in targets:
        print(f"ERROR: no se encontró el objetivo del capítulo {chapter_number} en el plan.", file=sys.stderr)
        return 2

    target = targets[chapter_number]
    standard = standard_for(target)
    text = chapter_path.read_text(encoding="utf-8-sig")
    prose = without_html_comments(text)

    words = count_words(text)
    lower = round(target * 0.90)
    upper = round(target * 1.10)
    if not lower <= words <= upper:
        errors.append(f"Extensión: {words} palabras; rango exigido: {lower}–{upper}.")

    title_match = re.search(r"(?m)^#\s+.+\{#(sec-[A-Za-z0-9_-]+)\}\s*$", text)
    if not title_match:
        errors.append("El título H1 no tiene una etiqueta única con prefijo sec-.")

    if re.search(r"\b(?:ESQUELETO|TODO|PENDIENTE|POR ESCRIBIR)\b", text):
        errors.append("Quedan marcadores de contenido incompleto.")

    opening = prose.split("\n", 1)[1] if "\n" in prose else ""
    opening = re.sub(r"(?ms)^\s*(?:##[^\n]*\n|:::[^\n]*\n|\s)+", "", opening)
    if re.match(r"(?i)En este capítulo\b", opening):
        errors.append("La apertura usa la fórmula prohibida 'En este capítulo…'.")

    citations = citation_keys(text)
    key_locations = bibliography_key_locations()
    known_keys = set(key_locations)
    scholarly_keys = set(bibliography_key_locations((ROOT / "book.bib",)))
    duplicate_keys = {
        key: locations for key, locations in key_locations.items() if len(locations) > 1
    }
    if duplicate_keys:
        details = "; ".join(
            f"{key} ({', '.join(locations)})"
            for key, locations in sorted(duplicate_keys.items())
        )
        errors.append("Claves bibliográficas duplicadas: " + details + ".")
    missing_bibliography = sorted(citations - known_keys)
    if missing_bibliography:
        errors.append("Claves ausentes de la bibliografía: " + ", ".join(missing_bibliography) + ".")

    verification_path, rows, verification_errors = source_verification_rows(args.ronda)
    errors.extend(verification_errors)
    verified, row_errors = verified_keys_for_chapter(rows, relative_name, known_keys)
    errors.extend(row_errors)
    scholarly_citations = citations & scholarly_keys
    unverified = sorted(scholarly_citations - verified)
    if unverified:
        errors.append(
            f"Citas sin verificación para {relative_name} en {verification_path.relative_to(ROOT)}: "
            + ", ".join(unverified)
            + "."
        )
    add_minimum_error(
        errors,
        "Fuentes sustantivas únicas verificadas",
        len(scholarly_citations & verified),
        standard.references,
    )

    markers, marker_errors = example_markers(text)
    errors.extend(marker_errors)
    valid_markers = [(kind, description) for kind, description in markers if kind in EXAMPLE_KINDS]
    latin_american = sum(kind.startswith("latam-") for kind, _ in valid_markers)
    add_minimum_error(errors, "Ejemplos concretos marcados", len(valid_markers), standard.examples)
    add_minimum_error(
        errors,
        "Ejemplos latinoamericanos marcados",
        latin_american,
        standard.latin_american_examples,
    )
    if valid_markers and latin_american <= len(valid_markers) / 2:
        errors.append(
            f"Los ejemplos latinoamericanos no son mayoría: {latin_american} de {len(valid_markers)}."
        )

    figures, figure_errors = figure_labels(text)
    errors.extend(figure_errors)
    add_minimum_error(errors, "Figuras etiquetadas", len(figures), 2)
    for label in sorted(figures):
        if f"@{label}" not in prose:
            errors.append(f"La figura {label} no está referenciada en la prosa.")

    tables, table_errors = table_labels(text)
    errors.extend(table_errors)
    add_minimum_error(errors, "Tablas etiquetadas", len(tables), 2)
    for label in sorted(tables):
        if f"@{label}" not in prose:
            errors.append(f"La tabla {label} no está referenciada en la prosa.")

    callouts, _, callout_errors = callout_metrics(text)
    errors.extend(callout_errors)
    development_callouts = [kind for kind in callouts if kind != "tip"]
    add_minimum_error(errors, "Callouts de desarrollo", len(development_callouts), 4)
    if len(set(development_callouts)) < 2:
        errors.append("Los callouts de desarrollo deben usar al menos dos tipos distintos.")
    if callouts.count("tip") != 1:
        errors.append("Debe existir exactamente un .callout-tip: el ejercicio final.")

    all_section_labels: dict[str, list[str]] = {}
    for other_chapter in chapters:
        other_text = (ROOT / other_chapter).read_text(encoding="utf-8-sig")
        for label in re.findall(r"(?m)^#\s+.+\{#(sec-[A-Za-z0-9_-]+)\}\s*$", other_text):
            all_section_labels.setdefault(label, []).append(other_chapter)
    duplicate_labels = {
        label: files for label, files in all_section_labels.items() if len(files) > 1
    }
    if duplicate_labels:
        details = "; ".join(
            f"{label} ({', '.join(files)})" for label, files in sorted(duplicate_labels.items())
        )
        errors.append("Etiquetas de capítulo duplicadas: " + details + ".")

    chapter_crossrefs = set(re.findall(r"@((?:sec-)[A-Za-z0-9_-]+)", prose))
    broken_crossrefs = sorted(chapter_crossrefs - set(all_section_labels))
    if broken_crossrefs:
        errors.append("Referencias cruzadas inexistentes: " + ", ".join(broken_crossrefs) + ".")
    if title_match:
        chapter_crossrefs.discard(title_match.group(1))
    add_minimum_error(errors, "Referencias cruzadas a capítulos", len(chapter_crossrefs), 2)

    print(f"Capítulo {chapter_number}: {relative_name}")
    print(f"Tipo: {standard.name}; objetivo: {target}; rango: {lower}–{upper}")
    print(
        "Métricas: "
        f"{words} palabras; {len(scholarly_citations & verified)} fuentes verificadas; "
        f"{len(valid_markers)} ejemplos ({latin_american} latinoamericanos); "
        f"{len(figures)} figuras; {len(tables)} tablas; "
        f"{len(development_callouts)} callouts; {len(chapter_crossrefs)} referencias cruzadas."
    )

    if errors:
        print("\nNO APROBADO")
        for error in errors:
            print(f"- {error}")
        print("\nCorrige el capítulo y vuelve a ejecutar este comando.")
        return 1

    print("\nAPROBADO: supera la puerta automática. Falta la revisión editorial manual y el render.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())