from __future__ import annotations

import csv
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from typing import Callable


ROOT = Path(__file__).resolve().parents[1]

from scripts.construir_base_casos import build_database
from scripts.validar_casos import SCHEMAS, validate_catalog


class CatalogValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.catalog = Path(self.temporary_directory.name) / "casos-investigacion"
        self.catalog.mkdir()
        source_catalog = ROOT / "casos-investigacion"
        shutil.copy2(source_catalog / "taxonomia.json", self.catalog / "taxonomia.json")
        for filename in SCHEMAS:
            shutil.copy2(source_catalog / filename, self.catalog / filename)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def rewrite_csv(
        self, filename: str, mutation: Callable[[list[dict[str, str]]], None]
    ) -> None:
        path = self.catalog / filename
        with path.open(encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            fieldnames = list(reader.fieldnames or [])
            rows = list(reader)
        mutation(rows)
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames, lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    def assert_invalid(self, expected_message: str) -> None:
        _, errors = validate_catalog(self.catalog)
        self.assertTrue(errors, "El catálogo alterado debería fallar.")
        self.assertTrue(
            any(expected_message in error for error in errors),
            f"No se encontró {expected_message!r} en: {errors}",
        )

    def test_seed_catalog_is_valid(self) -> None:
        metrics, errors = validate_catalog(self.catalog)
        self.assertEqual([], errors)
        self.assertEqual(6, metrics["cases"])
        self.assertEqual(23, metrics["problems"])

    def test_rejects_unresolved_allegation_status(self) -> None:
        self.rewrite_csv(
            "casos.csv",
            lambda rows: rows[0].__setitem__("evidence_status", "unresolved_allegation"),
        )
        self.assert_invalid("las acusaciones no resueltas no son publicables")

    def test_rejects_duplicate_primary_doi(self) -> None:
        def duplicate_doi(rows: list[dict[str, str]]) -> None:
            rows[1]["primary_doi"] = rows[0]["primary_doi"]

        self.rewrite_csv("casos.csv", duplicate_doi)
        self.assert_invalid("primary_doi duplicado")

    def test_rejects_orphan_source(self) -> None:
        self.rewrite_csv(
            "fuentes.csv",
            lambda rows: rows[0].__setitem__("case_id", "caso-inexistente"),
        )
        self.assert_invalid("case_id huérfano caso-inexistente")

    def test_rejects_primary_doi_without_primary_source(self) -> None:
        self.rewrite_csv(
            "casos.csv",
            lambda rows: rows[0].__setitem__("primary_doi", "10.9999/no-existe"),
        )
        self.assert_invalid("primary_doi no corresponde a una fuente primary_research")

    def test_rejects_status_without_required_evidence(self) -> None:
        def remove_expert_critique(rows: list[dict[str, str]]) -> None:
            for row in rows:
                if row["source_id"] == "sport-gelman":
                    row["source_role"] = "discovery_lead"

        self.rewrite_csv("fuentes.csv", remove_expert_critique)
        self.assert_invalid("evidence_status=published_critique exige una fuente")

    def test_builds_queryable_database(self) -> None:
        output = Path(self.temporary_directory.name) / "casos.sqlite"
        metrics = build_database(self.catalog, output)
        self.assertEqual(6, metrics["cases"])

        with closing(sqlite3.connect(output)) as connection:
            self.assertEqual(6, connection.execute("SELECT count(*) FROM casos").fetchone()[0])
            self.assertEqual(
                0,
                connection.execute("SELECT count(*) FROM pragma_foreign_key_check").fetchone()[0],
            )
            row = connection.execute(
                """
                SELECT problem_codes, source_count
                FROM casos_resumen
                WHERE case_id = 'nairobi-water-rct'
                """
            ).fetchone()
        self.assertIsNotNone(row)
        self.assertIn("informed_consent", row[0])
        self.assertEqual(5, row[1])


if __name__ == "__main__":
    unittest.main()