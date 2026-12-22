"""Tests for the built-in material library in chem.py (standard library unittest).

Every formula is compared with the composition listed in PubChem, because a wrong
formula gives a wrong mass to weigh. A new library entry needs a line in REFERENCE.
"""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import chem  # noqa: E402
from calc import perovskite_recipe  # noqa: E402

try:
    import solution_calculator
except ImportError:  # this Python was built without tkinter
    solution_calculator = None

# name: (molecular formula in PubChem, molar mass in g/mol, PubChem CID), checked 2026-12-22.
# The molar masses are worked out from the PubChem formula with standard atomic masses.
# P3HT is the repeat unit: the monomer 3-hexylthiophene (C10H16S) minus two H.
REFERENCE: dict[str, tuple[str, float, int]] = {
    # Precursors
    "PbI2": ("I2Pb", 461.01, 24931),
    "PbBr2": ("Br2Pb", 367.01, 24831),
    "PbCl2": ("Cl2Pb", 278.10, 24459),
    "SnI2": ("I2Sn", 372.52, 25138),
    "SnBr2": ("Br2Sn", 278.52, 66224),
    "SnCl2": ("Cl2Sn", 189.61, 24479),
    "GeI2": ("GeI2", 326.44, 6327215),
    "MAI": ("CH6IN", 158.97, 519034),
    "MABr": ("CH6BrN", 111.97, 3014526),
    "MACl": ("CH6ClN", 67.52, 6364545),
    "FAI": ("CH5IN2", 171.97, 89906651),
    "FABr": ("CH5BrN2", 124.97, 91972093),
    "FACl": ("CH5ClN2", 80.52, 10313058),
    "CsI": ("CsI", 259.81, 24601),
    "CsBr": ("BrCs", 212.81, 24592),
    "CsCl": ("ClCs", 168.36, 24293),
    "RbI": ("IRb", 212.37, 3423208),
    "RbCl": ("ClRb", 120.92, 62683),
    "GAI": ("CH6IN3", 186.98, 19820467),
    "GABr": ("CH6BrN3", 139.98, 71282),
    "PEAI": ("C8H12IN", 249.09, 91972166),
    "PEABr": ("C8H12BrN", 202.09, 70441016),
    "BAI": ("C4H12IN", 201.05, 88075134),
    "OAI": ("C8H20IN", 257.16, 22461615),
    "Pb(SCN)2": ("C2N2PbS2", 323.36, 11616),
    "MASCN": ("C2H6N2S", 90.14, 12324394),
    "KI": ("IK", 166.00, 4875),
    "NH4Cl": ("ClH4N", 53.49, 25517),
    "NH4SCN": ("CH4N2S", 76.12, 15666),
    "PbAc2·3H2O": ("C4H12O7Pb", 379.33, 22456),
    "CsAc": ("C2H3CsO2", 191.95, 5152919),
    "MDACl2": ("CH8Cl2N2", 118.99, 73995009),
    # Solvents
    "DMF": ("C3H7NO", 73.09, 6228),
    "DMSO": ("C2H6OS", 78.13, 679),
    "GBL": ("C4H6O2", 86.09, 7302),
    "NMP": ("C5H9NO", 99.13, 13387),
    "DMAc": ("C4H9NO", 87.12, 31374),
    "2-ME": ("C3H8O2", 76.09, 8019),
    "ACN": ("C2H3N", 41.05, 6342),
    "IPA": ("C3H8O", 60.10, 3776),
    "Chlorobenzene": ("C6H5Cl", 112.56, 7964),
    "o-DCB": ("C6H4Cl2", 147.00, 7239),
    "Chloroform": ("CHCl3", 119.37, 6212),
    "Toluene": ("C7H8", 92.14, 1140),
    "o-Xylene": ("C8H10", 106.17, 7237),
    "Anisole": ("C7H8O", 108.14, 7519),
    "THF": ("C4H8O", 72.11, 8028),
    "CS2": ("CS2", 76.13, 6348),
    "DIO": ("C8H16I2", 366.02, 90605),
    "1-CN": ("C10H7Cl", 162.62, 7003),
    "DPE": ("C12H10O", 170.21, 7583),
    # OPV materials
    "P3HT": ("C10H14S", 166.28, 566849),
    "PC61BM": ("C72H14O2", 910.90, 53384373),
    "PC71BM": ("C82H14O2", 1031.01, 71777692),
    "ICBA": ("C78H16", 952.99, 129319343),
    # Transport layer
    "spiro-OMeTAD": ("C81H68N4O8", 1225.45, 16161850),
    "P3HT (HTL)": ("C10H14S", 166.28, 566849),
    "CuSCN": ("CCuNS", 121.62, 61264),
    "NiO": ("NiO", 74.69, 179931),
    "Li-TFSI": ("C2F6LiNO4S2", 287.07, 3816071),
    "tBP": ("C9H13N", 135.21, 19878),
    "FK209": ("C42H45CoF18N12O12S6", 1503.15, 146012615),
    "BCP": ("C26H20N2", 360.46, 65149),
    "C60": ("C60", 720.66, 123591),
    "ZnO": ("OZn", 81.38, 3007857),
}

# Polymers, non-fullerene acceptors and dispersions that ship without a formula.
NO_FORMULA = {
    "PM6", "PM7", "PTB7-Th", "PBDB-T", "D18", "PTQ10", "Y6", "L8-BO", "BTP-eC9",
    "ITIC", "IT-4F", "PDINN", "PTAA", "PEDOT:PSS", "FK102", "SnO2 colloid",
    "TiO2 paste",
}

ENTRIES = [*chem.PRECURSORS, *chem.SOLVENTS, *chem.OPV_MATERIALS, *chem.TRANSPORT_MATERIALS]


def composition(molecular_formula: str) -> dict[str, float]:
    """Element counts of a plain formula, without using the parser under test."""
    counts: dict[str, float] = {}
    for symbol, number in re.findall(r"([A-Z][a-z]?)(\d*)", molecular_formula):
        counts[symbol] = counts.get(symbol, 0) + int(number or 1)
    return counts


class LibraryTests(unittest.TestCase):
    def test_every_entry_has_a_reference(self):
        names = [entry["name"] for entry in ENTRIES]
        self.assertEqual(sorted(names), sorted([*REFERENCE, *NO_FORMULA]))

    def test_formulas_match_pubchem(self):
        for entry in ENTRIES:
            if entry["name"] in REFERENCE:
                with self.subTest(entry["name"]):
                    self.assertEqual(chem.parse_formula(entry["formula"]),
                                     composition(REFERENCE[entry["name"]][0]))

    def test_molar_masses(self):
        library = chem.build_index(ENTRIES)
        for name, (_formula, mass, _cid) in REFERENCE.items():
            with self.subTest(name):
                self.assertAlmostEqual(chem.lookup_mw(name, library), mass, delta=0.0051)

    def test_entries_without_formula_have_no_molar_mass(self):
        library = chem.build_index(ENTRIES)
        for name in sorted(NO_FORMULA):
            with self.subTest(name):
                self.assertIsNone(chem.lookup_mw(name, library))

    def test_mdacl2_additive_mass(self):
        # 1 M x 1 mL = 1 mmol of formula units; 5 mol% = 0.05 mmol x 118.99 g/mol = 5.95 mg
        recipe = perovskite_recipe(
            a_sites=[("FA", 1)], b_sites=[("Pb", 1)], x_sites=[("I", 3)],
            conc_M=1.0, volume_mL=1.0, solvents=[("DMF", 1)],
            additives=[("MDACl2", 5)], library=chem.build_index(ENTRIES))
        row = next(r for r in recipe.rows if r.item == "MDACl2")
        self.assertAlmostEqual(row.mass_mg, 5.949, places=3)


class SavedLibraryTests(unittest.TestCase):
    """A library.json saved by 1.1.1 or older holds the wrong built-in formulas."""

    def test_wrong_formulas_are_corrected(self):
        entries = [{"name": name, "formula": formula, "note": "mine"}
                   for name, formula in chem.WRONG_FORMULAS.items()]
        self.assertEqual(sorted(chem.correct_saved_formulas(entries)), ["BCP", "ICBA", "MDACl2"])
        for entry in entries:
            with self.subTest(entry["name"]):
                self.assertAlmostEqual(chem.molar_mass(entry["formula"]),
                                       REFERENCE[entry["name"]][1], delta=0.0051)
                self.assertEqual(entry["note"], "mine")
        self.assertEqual(chem.correct_saved_formulas(entries), [])

    def test_other_entries_are_left_alone(self):
        entries = [
            {"name": "BCP", "formula": "C26H20N2"},        # already corrected by the user
            {"name": "ICBA", "formula": None, "mw": 950},  # the user's own value
            {"name": "MDACl2", "formula": "CH8N2Cl2·H2O"},
            {"name": "My salt", "formula": "C2H10N2Cl2"},  # same formula, another material
            {"formula": "C78H14"},
        ]
        before = [dict(entry) for entry in entries]
        self.assertEqual(chem.correct_saved_formulas(entries), [])
        self.assertEqual(entries, before)

    def test_built_in_library_needs_no_correction(self):
        self.assertEqual(chem.correct_saved_formulas([dict(entry) for entry in ENTRIES]), [])

    @unittest.skipIf(solution_calculator is None, "needs tkinter")
    def test_load_library_corrects_a_saved_file(self):
        saved = solution_calculator.default_library()
        for entries in saved.values():
            for entry in entries:
                entry["formula"] = chem.WRONG_FORMULAS.get(entry["name"], entry["formula"])
        saved["precursors"].append({"name": "My salt", "formula": "CsF"})
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "library.json"
            path.write_text(json.dumps(saved), encoding="utf-8")
            text = path.read_text(encoding="utf-8")
            with mock.patch.object(solution_calculator, "LIB_PATH", path):
                library, corrected = solution_calculator.load_library()
            self.assertEqual(path.read_text(encoding="utf-8"), text)  # the file is not touched
        self.assertEqual(corrected, ["MDACl2", "ICBA", "BCP"])
        expected = solution_calculator.default_library()
        expected["precursors"].append({"name": "My salt", "formula": "CsF"})
        self.assertEqual(library, expected)


if __name__ == "__main__":
    unittest.main()
