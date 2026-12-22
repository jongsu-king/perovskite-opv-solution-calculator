# Solution Preparation Calculator

**English** · [한국어](README.ko.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23682461.svg)](https://doi.org/10.5281/zenodo.23682461)
[![Latest release](https://img.shields.io/github/v/release/jongsu-king/perovskite-opv-solution-calculator)](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest)
[![Tests](https://github.com/jongsu-king/perovskite-opv-solution-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/jongsu-king/perovskite-opv-solution-calculator/actions/workflows/ci.yml)

A desktop GUI calculator for **solution-processed solar cells**. It converts a
target perovskite composition (`ABX3`), an organic donor:acceptor blend ratio or
a doped charge-transport recipe into the masses you actually weigh out and the
volumes you pipette. The interface is in English.

Pure Python standard library (tkinter). Ready-to-run programs for Windows, macOS
and Linux are on the [Releases page](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest), and installed copies update themselves.

Authors: Hyunsung Ji, Jongsu Lim, Kyungsik Kim, Jaeho Shin, Seung-Eon Lee, Jinho Lee · v1.1.2

![Perovskite tab with the composition on the left and the weighing table for six salts and two solvents on the right](docs/perovskite.png)

*A triple-cation recipe: enter `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3` at 1.2 M in
1 mL with 5% B-site excess and 30 mol% MACl, and read off what to weigh. The window
pictures on this page were taken with version 1.0; the calculations have not changed
since.*

## Contents

- [Download](#download)
- [Run from source](#run-from-source)
- [Quick start](#quick-start)
- [Tabs](#tabs)
- [How the numbers are calculated](#how-the-numbers-are-calculated)
- [Material library contents](#material-library-contents)
- [Formula notation](#formula-notation)
- [Files and export](#files-and-export)
- [Use it from Python](#use-it-from-python)
- [Layout](#layout)
- [Tests and validation](#tests-and-validation)
- [Assumptions and limits](#assumptions-and-limits)
- [Troubleshooting](#troubleshooting)
- [License and citation](#license-and-citation)
- [Problem reports](#problem-reports)

## Download

These files belong to the [latest release](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest), v1.1.2. Python is not needed.

| System | File | Size | What to do |
| --- | --- | ---: | --- |
| Windows 10/11 (64-bit) | [`Solution-Calculator-1.1.2-windows-x64-setup.exe`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-windows-x64-setup.exe) | 10.1 MB | Run it. No administrator rights needed. |
| Windows, no installation | [`Solution-Calculator-1.1.2-windows-x64-portable.zip`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-windows-x64-portable.zip) | 11.9 MB | Unzip and run `SolutionCalculator.exe`. |
| macOS 11+, Apple silicon | [`Solution-Calculator-1.1.2-macos-arm64.dmg`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-macos-arm64.dmg) | 12.6 MB | Open it and drag the app to Applications. |
| macOS 11+, Intel | [`Solution-Calculator-1.1.2-macos-x86_64.dmg`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-macos-x86_64.dmg) | 13.3 MB | Open it and drag the app to Applications. |
| Ubuntu 22.04+ / Debian 12+ | [`solution-calculator_1.1.2_amd64.deb`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/solution-calculator_1.1.2_amd64.deb) | 18.9 MB | `sudo apt install ./solution-calculator_1.1.2_amd64.deb` |
| Other Linux (x86-64, glibc 2.35+) | [`Solution-Calculator-1.1.2-linux-x86_64.tar.gz`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-linux-x86_64.tar.gz) | 24.2 MB | Unpack and run `install.sh`. |

**Unsigned builds.** The programs are not code-signed, so the first start asks once.
On Windows, click **More info** and then **Run anyway**. On macOS, open **System Settings →
Privacy & Security** and click **Open Anyway**. `SHA256SUMS.txt` in the release lists the
checksum of every file.

Step-by-step instructions, the first-start security prompts of unsigned builds,
checksums and uninstalling are in **[docs/INSTALL.md](docs/INSTALL.md)**.

**Automatic updates.** An installed copy checks GitHub once a day, downloads a newer
release, verifies it against the release's `SHA256SUMS.txt` and installs it when you
close the program. Help → Automatic updates switches this to *only tell me* or *off*.
Details: [docs/INSTALL.md#automatic-updates](docs/INSTALL.md#automatic-updates).

**If you installed 1.1.0 on a Mac or Linux, install the latest version once by hand.** Version 1.1.0
could not verify GitHub's certificate there, so it never finds an update. Windows copies
of 1.1.0 update normally.

## Run from source

```bash
git clone https://github.com/jongsu-king/perovskite-opv-solution-calculator.git
cd perovskite-opv-solution-calculator
python3 solution_calculator.py
```

On macOS you can also double-click `run.command` in Finder.
Requires Python 3.10+ with tkinter (macOS / Windows / Linux). Python from python.org
includes tkinter. Homebrew needs `brew install python-tk`, and Debian/Ubuntu needs
`sudo apt install python3-tk`.

`--version` prints the version, `--update` checks GitHub for a newer release, and
`--selftest` computes a recipe without opening the window:

```console
$ python3 solution_calculator.py --selftest
{
  "version": "1.1.2",
  "frozen": false,
  "perovskite_rows": 4,
  "ok": true
}
```

## Quick start

1. In the **Perovskite** tab choose the preset
   `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3 (triple cation)`.
2. Keep 1.2 M and 1.0 mL, and enter `5` as *B-site excess*.
3. Under *Additives*, choose `MACl` and enter `30`.
4. Press **Calculate**. The table shows the values of the picture above: 432.75 mg PbI2,
   117.92 mg PbBr2, 15.59 mg CsI, 163.03 mg FAI, 30.52 mg MAI, 24.31 mg MACl, 800 µL DMF
   and 200 µL DMSO.
5. Use **Copy** or **Export CSV** for the lab notebook, and **Save recipe** to reuse the
   inputs.

## Tabs

### 1. Perovskite

Enter an `ABX3` composition and get the precursor salt masses plus solvent volumes.
Nine presets cover common compositions, from `MAPbI3` to `Cs0.17FA0.83Pb(I0.83Br0.17)3`
and `FASnI3`.

- **Composition** — A-site (MA/FA/Cs/…), B-site (Pb/Sn/Ge) and X-site (I/Br/Cl)
  as relative ratios; they are normalized automatically to A = 1, B = 1, X = 3.
- **Halide allocation** — the same composition gives different recipes depending
  on whether Br comes from `PbBr2` or from `FABr`/`MABr`. Set `Br → BX2 = 100%`
  to source it from PbBr2, or `0%` to source it from the A-site bromides.
  If the A-site salt budget is exceeded, the split is adjusted automatically and
  a warning is shown. The defaults are 100% for Br and I and 0% for Cl.
- **B-site excess** — the usual `5% PbI2 excess` practice, entered as a percentage. It is
  applied to every B-site salt, so in a mixed-halide recipe PbBr2 is increased as well.
- **Additives** — e.g. `30 mol% MACl`, given as mol% of the formula unit.
- **Solvents** — a volume ratio such as `DMF : DMSO = 4 : 1`.

Example — `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`, 1.2 M, 1 mL, Br→PbBr2 100%,
5% B-site excess:

| Component | Weigh |
| --- | --- |
| PbI2 | 432.7 mg |
| PbBr2 | 117.9 mg |
| CsI | 15.6 mg |
| FAI | 163.0 mg |
| MAI | 30.5 mg |
| DMF / DMSO | 800 µL / 200 µL |

![Bar chart of the salt masses for the same composition with bromide taken from PbBr2 or from the A-site bromides](docs/halide-routes.png)

*The same composition without excess, once with all Br from PbBr2 and once with all Br
from the A-site salts. The individual masses differ, and the total is 733.58 mg in both
cases. Calculated with `calc.py` and drawn with matplotlib.*

### 2. Organic solar cell

![Organic solar cell tab with a PM6:Y6 blend in chloroform and 0.5 vol% 1-chloronaphthalene](docs/opv.png)

*PM6 : Y6 = 1 : 1.2 at 16 mg/mL: 7.27 mg PM6, 8.73 mg Y6, 995 µL chloroform and 5 µL 1-CN.*

- **Total concentration + weight ratio** (e.g. 16 mg/mL, PM6:Y6 = 1:1.2), or an
  **individual concentration (mg/mL)** per material.
- **Additives** — DIO, 1-CN, DPE … as `vol%` of the total volume; that volume is
  subtracted from the solvent. Additives with a known density also report a mass.
- **Presets** — P3HT:PC61BM, PTB7-Th:PC71BM, PM6:Y6 and PBDB-T:ITIC.

### 3. Transport layer

![Transport layer tab with a spiro-OMeTAD recipe doped with Li-TFSI, tBP and FK209](docs/transport.png)

*Doped spiro-OMeTAD. The dopants add 75.3 µL, so the final host concentration is
67.24 mg/mL and not 72.3 mg/mL.*

Doped hole- and electron-transport solutions, where the dopants are pipetted
from stock solutions rather than weighed.

- **uL/mL** — µL of stock per mL of the solvent volume you enter, which is how the
  standard recipes are written; it scales automatically with the batch volume.
- **mol%** — relative to the host, for when you want to vary the doping level.
  Both inputs agree: the standard spiro recipe entered either way lands within
  0.03 µL.
- **mg/mL** — mass of dopant per mL of the solvent volume.
- Stock concentrations default to the library (Li-TFSI 520 mg/mL in ACN,
  FK209 300 mg/mL in ACN) and neat liquids such as tBP use their density.
- Dopants are added **on top of** the solvent volume, as in the published
  recipes; the summary reports the final volume and host concentration.

The standard doped spiro-OMeTAD solution (72.3 mg/mL in chlorobenzene, 1 mL) is
reproduced exactly: Li-TFSI 17.5 µL, tBP 28.8 µL, FK209 29 µL. Further presets are
spiro-OMeTAD without FK209, doped PTAA (10 mg/mL) and undoped P3HT (15 mg/mL).

### 4. Convert · Dilute

![Convert and dilute tab with a molar mass, a concentration conversion, a dilution and a stock calculation](docs/tools.png)

*The four calculators: molar mass, concentration conversion, dilution, and a target
solution from a stock.*

- Molar mass calculator — handles `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`,
  `Pb(OAc)2·3H2O`, `PEAI` and similar notation.
- `mg/mL ↔ mol/L`, with molar masses pulled from the library.
- Dilution `C1V1 = C2V2` — leave the unknown field empty.
- Prepare a target solution from a stock: 1 mL at 1.2 M from a 1.5 M stock needs 0.8 mL
  of stock and 0.2 mL of solvent.

### 5. Material library

![Material library tab listing precursors with formula and molar mass](docs/library.png)

*The built-in precursors with their molar masses, and the fields for adding a material.*

Browse, add, edit and delete precursors, solvents, organic materials and
transport-layer materials. Enter a
formula and the molar mass is derived; enter a density (g/mL) for solvents and
masses are reported alongside volumes. `Save library.json` persists your changes.

## How the numbers are calculated

```mermaid
flowchart LR
    U["Inputs in a tab<br/>solution_calculator.py"] --> C["Recipe functions<br/>calc.py"]
    L["Material library<br/>chem.py + library.json"] --> C
    F["Formula parser and<br/>atomic masses<br/>chem.py"] --> L
    C --> R["Table, summary, warnings"]
    R --> X["Copy · CSV"]
    U --> J["Recipe JSON"]
```

**Perovskite** (`perovskite_recipe`). The ratios are scaled to A = 1, B = 1, X = 3. With
concentration *c* and volume *V*, the batch contains *n* = *c·V* of formula units. Of each
halide, the part you allocate to the B site is supplied as BX2 (two halides per metal), the
rest as AX. Two of the three halides belong to the B-site salts and one to the A-site salts;
if your percentages break this rule, they are shifted and a warning appears.

```text
m(BX2)      = n · f_B · x_B(X) / 2 · (1 + excess/100) · M(BX2)
m(AX)       = n · f_A · x_A(X) · M(AX)
m(additive) = n · mol%/100 · M(additive)
V(solvent)  = V · ratio / sum of ratios
```

`f` is the site fraction of the metal or cation, and `x_B + x_A` is the amount of that halide
per formula unit.

**Worked example, checked by hand.** `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`, 1.2 M, 1 mL,
5% excess, 30 mol% MACl, so *n* = 1.2 mmol. Br: 3 × 0.17 = 0.51 per formula unit, all from
PbBr2. The B site then still takes 2 − 0.51 = 1.49 I, and the A site takes 1 I.

| Component | By hand | Program |
| --- | --- | ---: |
| PbI2 | 1.2 × 1.49/2 × 1.05 × 461.008 | 432.75 mg |
| PbBr2 | 1.2 × 0.51/2 × 1.05 × 367.008 | 117.92 mg |
| CsI | 1.2 × 0.05 × 259.809 | 15.59 mg |
| FAI | 1.2 × 0.79 × 171.969 | 163.03 mg |
| MAI | 1.2 × 0.16 × 158.970 | 30.52 mg |
| MACl | 1.2 × 0.30 × 67.516 | 24.31 mg |

A second check: without excess and additive, the salts must add up to *n* times the molar mass
of the perovskite. 1.2 mmol × 611.319 g/mol = 733.58 mg, which is the total the program gives.

**Blend** (`opv_recipe`). *m*ᵢ = *c*(total) · *V* · *w*ᵢ / Σ*w*, or *c*ᵢ · *V* with individual
concentrations. The solvent volume is *V* minus the additive volume.

**Transport layer** (`transport_recipe`). The dopants go on top of the solvent volume *V*:

```text
uL/mL : volume = value · V             mass = volume · stock (or density)
mol%  : mass = n(host) · value/100 · M  volume = mass / stock (or density)
mg/mL : mass = value · V               volume = mass / stock (or density)
final host concentration = m(host) / (V + sum of dopant volumes)
```

For Li-TFSI in the standard recipe: 17.5 µL × 520 mg/mL = 9.10 mg = 0.0317 mmol, which is
53.7 mol% of 0.0590 mmol spiro-OMeTAD.

**Convert · Dilute.** *c*(mol/L) = *c*(mg/mL) / *M*, and *C*₁*V*₁ = *C*₂*V*₂.

## Material library contents

| Category | Entries | Data |
| --- | --- | --- |
| Precursors (32) | PbI2, PbBr2, PbCl2, SnI2, SnBr2, SnCl2, GeI2; MA, FA, Cs, Rb, GA, PEA, BA and OA halides; additives such as Pb(SCN)2, MASCN, KI, NH4Cl, NH4SCN, PbAc2·3H2O, CsAc, MDACl2 | formula |
| Solvents (19) | DMF, DMSO, GBL, NMP, DMAc, 2-ME, ACN, IPA, chlorobenzene, o-DCB, chloroform, toluene, o-xylene, anisole, THF, CS2; additives DIO, 1-CN, DPE | formula, density |
| OPV materials (16) | donors P3HT, PM6, PM7, PTB7-Th, PBDB-T, D18, PTQ10; acceptors PC61BM, PC71BM, ICBA, Y6, L8-BO, BTP-eC9, ITIC, IT-4F; PDINN | formula for P3HT (repeat unit) and the fullerenes only |
| Transport layer (15) | spiro-OMeTAD, PTAA, P3HT, PEDOT:PSS, CuSCN, NiO; dopants Li-TFSI, tBP, FK209, FK102; BCP, C60, SnO2, TiO2, ZnO | formula where defined; stock concentration or density of the dopants |

**Three built-in formulas were wrong up to v1.1.1. Version 1.1.2 corrects them.** Repeat any
mol% or molar calculation that you made with these materials in an older version. The new
formulas are those listed in PubChem; the molar masses use the program's atomic masses.

| Material | Up to v1.1.1 (wrong) | From v1.1.2 | Mass calculated from a molar amount was |
| --- | --- | --- | --- |
| MDACl2 (methylenediammonium dichloride) | C2H10N2Cl2, 133.02 g/mol | CH8N2Cl2, 118.99 g/mol | 11.8% too high |
| BCP (bathocuproine) | C20H16N2, 284.36 g/mol | C26H20N2, 360.46 g/mol | 21.1% too low |
| ICBA (indene-C60 bisadduct) | C78H14, 950.97 g/mol | C78H16, 952.99 g/mol | 0.2% too low |

**A `library.json` saved by v1.1.1 or older still holds the wrong formulas.** Version 1.1.2
corrects them when it loads the file and names them in the status bar at the bottom of the
window. Press **Save library.json** to write the correction to the file. Only these three
entries are changed, and only if they still have the old formula; your own materials and edits
stay as they are.

In v1.1.1 or older, correct them by hand: select the entry in the Library tab (MDACl2 is under
*Precursors*, ICBA under *OPV materials*, BCP under *Transport layer*), type the new formula and
press **Add / Update**. After the third, press **Save library.json**.

## Formula notation

- Nested parentheses: `Cs0.05(FA0.83MA0.17)0.95Pb(I0.83Br0.17)3`
- Fractional subscripts: `Cs0.05`
- Hydrates: `Pb(OAc)2·3H2O` (`·`, `*` and `.` are all accepted)
- Abbreviations: `MA`, `FA`, `GA`, `EA`, `PA`, `BA`, `OA`, `PEA`, `PMA`, `TBA`,
  `OAc`, `Me`, `Et`, `Ph`

## Files and export

| Action | File | Contents |
| --- | --- | --- |
| **Copy** | clipboard | table and summary as plain text, ready for a lab notebook |
| **Export CSV** | `recipe.csv` | table with unrounded numbers, then summary and warnings; UTF-8 with a byte-order mark, so it opens directly in Excel |
| **Save recipe / Load** | `.json` | the full set of inputs of one tab, not the results |
| **Save library.json** | `library.json` | the four material lists: `precursors`, `solvents`, `opv`, `transport` |

A saved perovskite recipe looks like this. Every value is stored as the text in the field.

```json
{
  "a": [["Cs", "0.05"], ["FA", "0.79"], ["MA", "0.16"]],
  "b": [["Pb", "1"]],
  "x": [["I", "2.49"], ["Br", "0.51"]],
  "conc": "1.2",
  "volume": "1.0",
  "excess": "5",
  "alloc": {"Br": "100", "Cl": "0", "I": "100"},
  "additives": [["MACl", "30"]],
  "solvents": [["DMF", "4"], ["DMSO", "1"]]
}
```

Load a file in the same tab it was saved from. The file does not record which tab it belongs to.

An installed copy keeps `library.json` in your settings folder, a copy run from source keeps
it next to `solution_calculator.py`:

| System | Settings folder |
| --- | --- |
| Windows | `%APPDATA%\Solution Preparation Calculator` |
| macOS | `~/Library/Application Support/Solution Preparation Calculator` |
| Linux | `~/.config/Solution Preparation Calculator` |

## Use it from Python

`calc.py` and `chem.py` need neither the window nor tkinter. Run this in the repository folder:

```python
import chem
from calc import perovskite_recipe

library = {e["name"]: e for e in chem.PRECURSORS + chem.SOLVENTS}
recipe = perovskite_recipe(
    a_sites=[("Cs", 0.05), ("FA", 0.79), ("MA", 0.16)],
    b_sites=[("Pb", 1)],
    x_sites=[("I", 0.83), ("Br", 0.17)],
    conc_M=1.2, volume_mL=1.0,
    solvents=[("DMF", 4), ("DMSO", 1)],
    additives=[("MACl", 30)],
    excess_b_pct=5, library=library)

for row in recipe.rows:
    volume = f"{row.volume_uL:6.1f} µL" if row.volume_uL else ""
    print(f"{row.item:6} {row.mass_mg:7.2f} mg {volume}".rstrip())
```

```text
PbBr2   117.92 mg
PbI2    432.75 mg
CsI      15.59 mg
FAI     163.03 mg
MAI      30.52 mg
MACl     24.31 mg
DMF     755.20 mg  800.0 µL
DMSO    220.00 mg  200.0 µL
```

`recipe.summary` and `recipe.warnings` hold the text below the table. Inputs that cannot be
calculated raise `CalcError`.

## Layout

| File | Purpose |
| --- | --- |
| `solution_calculator.py` | GUI (entry point) |
| `calc.py` | Calculation logic — importable without the GUI |
| `chem.py` | Formula parser, molar masses, built-in material library |
| `selfupdate.py` | Automatic updates from GitHub Releases (installed copies) |
| `packaging/` | PyInstaller spec, Windows installer, macOS disk image and Linux package scripts |
| `tests/` | Tests of the built-in material library and of the updater |
| `docs/` | Installation guide, release notes, screenshots |
| `library.json` | Your own materials (created when you save from the Library tab; an installed copy keeps it in your settings folder) |

## Tests and validation

```bash
python3 -m unittest discover -s tests
```

Of the 26 tests, 17 cover the updater. The other nine compare every built-in formula and molar
mass with PubChem, check the mass of one MDACl2 additive, and check that the wrong formulas in
an old `library.json` are corrected. The rest of the calculations have no unit tests; the continuous-integration run on Windows, macOS and Linux computes one MAPbI3 recipe with
`--selftest`. The worked example above was recalculated by hand from the atomic masses and
agrees with the program in every row. The results have not been compared with weighed and
analysed solutions.

## Assumptions and limits

- Solvent volumes **ignore the volume of the solutes**, which is the usual
  practice in solution processing. Use a volumetric flask if you need the exact
  final volume.
- The perovskite concentration is the molarity of the **formula unit**, i.e. of
  the B-site metal.
- A warning appears when a component falls below 2 mg (1 mg for blends), where
  weighing error dominates and a stock solution is more reliable.
- Polymers and non-fullerene acceptors (PM6, Y6, ITIC …) ship without a molar
  mass, since blends are mass-based. If you need molar amounts, add a formula in the
  Library tab, or an `"mw"` value to the entry in `library.json`.
- All materials are taken as 100% pure and dry. Correct for purity or water content yourself.
- Solubility, stability and safety are not checked. A recipe that can be calculated is not
  necessarily one that dissolves.
- Densities are fixed library values without a temperature correction.
- Library entries saved by an older version stay as they are after an update, because the
  saved file replaces the built-in list. The only exception is the
  [three corrected formulas](#material-library-contents). **Restore defaults** loads the
  built-in list again, without the materials you added; press **Save library.json** to keep it.

## Troubleshooting

- **The first start is blocked.** See *Unsigned builds* under [Download](#download).
- **`No module named '_tkinter'`** when running from source. This Python was built without Tk;
  see [Run from source](#run-from-source).
- **"The I allocation was adjusted automatically".** The percentages asked for more halide on
  the A site than the cations can carry. The table shows the corrected split.
- **"No molar mass found for …".** The name is not in the library and is not a formula. Add it
  in the Library tab with a formula.
- **"mol% needs the molar mass of PTAA".** Polymer hosts have no molar mass. Enter the dopants
  in uL/mL or mg/mL.
- **A new material is gone after a restart.** Press **Save library.json** after adding it.

## License and citation

MIT — Copyright (c) 2026 Jongsu Lim. See [LICENSE](LICENSE).

Free to use, modify and redistribute as long as the copyright notice is kept.
If it helps your research, a citation is appreciated:

```
H. Ji, J. Lim, K. Kim, J. Shin, S. Lee, J. Lee,
Solution Preparation Calculator for Perovskite and Organic Solar Cells,
v1.1.2 (2026). Zenodo. https://doi.org/10.5281/zenodo.25517161
```

The DOI [10.5281/zenodo.23682461](https://doi.org/10.5281/zenodo.23682461) always leads to
the latest archived release. The full metadata is in [CITATION.cff](CITATION.cff).

## Problem reports

Please use the [issue tracker](https://github.com/jongsu-king/perovskite-opv-solution-calculator/issues). Give the version, the operating system, the
inputs or the saved recipe file, and the result you expected.
