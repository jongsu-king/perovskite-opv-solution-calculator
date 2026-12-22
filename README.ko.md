# Solution Preparation Calculator — 태양전지 용액 제조 계산기

[English](README.md) · **한국어**

[![라이선스: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![의존성 없음](https://img.shields.io/badge/dependencies-none-brightgreen)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23682461.svg)](https://doi.org/10.5281/zenodo.23682461)
[![최신 릴리스](https://img.shields.io/github/v/release/jongsu-king/perovskite-opv-solution-calculator)](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest)
[![Tests](https://github.com/jongsu-king/perovskite-opv-solution-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/jongsu-king/perovskite-opv-solution-calculator/actions/workflows/ci.yml)

**용액 공정 태양전지**를 위한 데스크톱 계산기입니다. 목표 페로브스카이트 조성(`ABX3`), 유기 도너:억셉터 블렌드 비율, 도핑된 전하 수송층 조성을 넣으면 실제로 달아야 할 질량과 피펫으로 넣을 부피가 나옵니다. 프로그램 화면은 영어입니다.

Python 표준 라이브러리(tkinter)만 씁니다. Windows, macOS, Linux에서 바로 실행되는 프로그램이 [릴리스 페이지](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest)에 있고, 설치한 프로그램은 스스로 업데이트됩니다.

저자: Hyunsung Ji, Jongsu Lim, Kyungsik Kim, Jaeho Shin, Seung-Eon Lee, Jinho Lee · v1.1.2

![왼쪽에 조성, 오른쪽에 염 여섯 가지와 용매 두 가지의 칭량표가 있는 페로브스카이트 탭](docs/perovskite.png)

*삼중 양이온 조성의 예입니다. `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`을 1.2 M, 1 mL, B 자리 5% 과량, MACl 30 mol%로 넣고 달아야 할 양을 읽습니다. 이 문서의 창 그림은 1.0 버전에서 찍었으며, 그 뒤로 계산은 바뀌지 않았습니다.*

## 목차

- [내려받기](#내려받기)
- [소스에서 실행](#소스에서-실행)
- [빠른 시작](#빠른-시작)
- [탭](#탭)
- [계산 방법](#계산-방법)
- [재료 라이브러리 내용](#재료-라이브러리-내용)
- [화학식 표기](#화학식-표기)
- [파일과 내보내기](#파일과-내보내기)
- [Python에서 쓰기](#python에서-쓰기)
- [파일 구성](#파일-구성)
- [테스트와 검증](#테스트와-검증)
- [가정과 한계](#가정과-한계)
- [문제 해결](#문제-해결)
- [라이선스와 인용](#라이선스와-인용)
- [문제 신고](#문제-신고)

## 내려받기

[최신 릴리스](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/latest) v1.1.2의 파일입니다. Python은 필요 없습니다.

| 시스템 | 파일 | 크기 | 방법 |
| --- | --- | ---: | --- |
| Windows 10/11 (64비트) | [`Solution-Calculator-1.1.2-windows-x64-setup.exe`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-windows-x64-setup.exe) | 10.1 MB | 실행합니다. 관리자 권한은 필요 없습니다. |
| Windows, 설치 없이 | [`Solution-Calculator-1.1.2-windows-x64-portable.zip`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-windows-x64-portable.zip) | 11.9 MB | 풀고 `SolutionCalculator.exe`를 실행합니다. |
| macOS 11 이상, Apple 실리콘 | [`Solution-Calculator-1.1.2-macos-arm64.dmg`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-macos-arm64.dmg) | 12.6 MB | 열어서 앱을 응용 프로그램 폴더로 끌어 놓습니다. |
| macOS 11 이상, Intel | [`Solution-Calculator-1.1.2-macos-x86_64.dmg`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-macos-x86_64.dmg) | 13.3 MB | 열어서 앱을 응용 프로그램 폴더로 끌어 놓습니다. |
| Ubuntu 22.04 이상 / Debian 12 이상 | [`solution-calculator_1.1.2_amd64.deb`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/solution-calculator_1.1.2_amd64.deb) | 18.9 MB | `sudo apt install ./solution-calculator_1.1.2_amd64.deb` |
| 그 밖의 Linux (x86-64, glibc 2.35 이상) | [`Solution-Calculator-1.1.2-linux-x86_64.tar.gz`](https://github.com/jongsu-king/perovskite-opv-solution-calculator/releases/download/v1.1.2/Solution-Calculator-1.1.2-linux-x86_64.tar.gz) | 24.2 MB | 풀고 `install.sh`를 실행합니다. |

**서명되지 않은 빌드.** 코드 서명이 없어서 처음 실행할 때 한 번 확인을 거칩니다. Windows에서는 **추가 정보**를 누르고 **실행**을 누르세요. macOS에서는 **시스템 설정 → 개인정보 보호 및 보안**을 열고 **그래도 열기**를 누르세요. 모든 파일의 체크섬은 릴리스의 `SHA256SUMS.txt`에 있습니다.

단계별 설치 방법, 서명되지 않은 빌드의 첫 실행 경고, 체크섬 확인, 제거 방법은 [docs/INSTALL.md](docs/INSTALL.md)(영어)에 있습니다.

**자동 업데이트.** 설치한 프로그램은 하루에 한 번 GitHub를 확인하고, 새 릴리스를 받아 `SHA256SUMS.txt`와 대조한 뒤 프로그램을 닫을 때 설치합니다. Help → Automatic updates에서 *only tell me*(알리기만)나 *off*(끄기)로 바꿀 수 있습니다. 자세한 내용은 [docs/INSTALL.md#automatic-updates](docs/INSTALL.md#automatic-updates)에 있습니다.

**Mac이나 Linux에 1.1.0을 설치했다면 최신 버전을 한 번 직접 설치하세요.** 1.1.0은 이 시스템에서 GitHub 인증서를 확인하지 못해 업데이트를 찾지 못합니다. Windows의 1.1.0은 정상적으로 업데이트됩니다.

## 소스에서 실행

```bash
git clone https://github.com/jongsu-king/perovskite-opv-solution-calculator.git
cd perovskite-opv-solution-calculator
python3 solution_calculator.py
```

macOS에서는 Finder에서 `run.command`를 두 번 클릭해도 됩니다. tkinter가 있는 Python 3.10 이상이 필요합니다(macOS / Windows / Linux). python.org의 Python에는 tkinter가 들어 있습니다. Homebrew에서는 `brew install python-tk`, Debian/Ubuntu에서는 `sudo apt install python3-tk`가 필요합니다.

`--version`은 버전을 표시하고, `--update`는 GitHub에서 새 릴리스를 확인하며, `--selftest`는 창을 열지 않고 조성 하나를 계산합니다.

```console
$ python3 solution_calculator.py --selftest
{
  "version": "1.1.2",
  "frozen": false,
  "perovskite_rows": 4,
  "ok": true
}
```

## 빠른 시작

1. **Perovskite** 탭에서 프리셋 `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3 (triple cation)`을 고릅니다.
2. 1.2 M과 1.0 mL는 그대로 두고 *B-site excess*에 `5`를 넣습니다.
3. *Additives*에서 `MACl`을 고르고 `30`을 넣습니다.
4. **Calculate**를 누릅니다. 위 그림과 같은 값이 나옵니다. PbI2 432.75 mg, PbBr2 117.92 mg, CsI 15.59 mg, FAI 163.03 mg, MAI 30.52 mg, MACl 24.31 mg, DMF 800 µL, DMSO 200 µL입니다.
5. 실험 노트에 옮길 때는 **Copy**나 **Export CSV**를, 입력값을 다시 쓰려면 **Save recipe**를 누릅니다.

## 탭

### 1. 페로브스카이트 (Perovskite)

`ABX3` 조성을 넣으면 전구체 염의 질량과 용매 부피가 나옵니다. `MAPbI3`부터 `Cs0.17FA0.83Pb(I0.83Br0.17)3`, `FASnI3`까지 자주 쓰는 조성 아홉 가지가 프리셋으로 있습니다.

- **조성** — A 자리(MA/FA/Cs/…), B 자리(Pb/Sn/Ge), X 자리(I/Br/Cl)를 상대 비율로 넣습니다. A = 1, B = 1, X = 3으로 자동으로 맞춰집니다.
- **할로젠 배분** — 같은 조성이라도 Br을 `PbBr2`에서 가져오는지 `FABr`/`MABr`에서 가져오는지에 따라 칭량값이 달라집니다. `Br → BX2 = 100%`이면 PbBr2로, `0%`이면 A 자리 브로민화물로 넣습니다. A 자리 염이 담을 수 있는 양을 넘으면 배분을 자동으로 조정하고 경고를 표시합니다. 기본값은 Br과 I가 100%, Cl이 0%입니다.
- **B 자리 과량** — 흔히 쓰는 `PbI2 5% 과량`을 백분율로 넣습니다. B 자리 염 전체에 적용되므로 할로젠을 섞은 조성에서는 PbBr2도 함께 늘어납니다.
- **첨가제** — `MACl 30 mol%`처럼 화학식 단위에 대한 mol%로 넣습니다.
- **용매** — `DMF : DMSO = 4 : 1`처럼 부피비로 넣습니다.

예: `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`, 1.2 M, 1 mL, Br→PbBr2 100%, B 자리 5% 과량

| 성분 | 칭량값 |
| --- | --- |
| PbI2 | 432.7 mg |
| PbBr2 | 117.9 mg |
| CsI | 15.6 mg |
| FAI | 163.0 mg |
| MAI | 30.5 mg |
| DMF / DMSO | 800 µL / 200 µL |

![같은 조성에서 브로민을 PbBr2로 넣을 때와 A 자리 브로민화물로 넣을 때의 염 질량을 비교한 막대그래프](docs/halide-routes.png)

*과량 없이 같은 조성을 계산한 결과입니다. 한 번은 Br을 모두 PbBr2로, 한 번은 모두 A 자리 염으로 넣었습니다. 염마다 질량은 다르지만 합계는 둘 다 733.58 mg입니다. `calc.py`로 계산하고 matplotlib으로 그렸습니다.*

### 2. 유기 태양전지 (Organic solar cell)

![클로로폼에 녹인 PM6:Y6 블렌드와 1-클로로나프탈렌 0.5 vol%가 있는 유기 태양전지 탭](docs/opv.png)

*PM6 : Y6 = 1 : 1.2, 16 mg/mL의 예입니다. PM6 7.27 mg, Y6 8.73 mg, 클로로폼 995 µL, 1-CN 5 µL입니다.*

- **총 농도 + 무게비**(예: 16 mg/mL, PM6:Y6 = 1:1.2) 또는 재료별 **개별 농도**(mg/mL)로 넣습니다.
- **첨가제** — DIO, 1-CN, DPE 등을 전체 부피에 대한 `vol%`로 넣고, 그 부피만큼 용매를 뺍니다. 밀도를 아는 첨가제는 질량도 표시합니다.
- **프리셋** — P3HT:PC61BM, PTB7-Th:PC71BM, PM6:Y6, PBDB-T:ITIC가 있습니다.

### 3. 수송층 (Transport layer)

![Li-TFSI, tBP, FK209로 도핑한 spiro-OMeTAD 조성이 있는 수송층 탭](docs/transport.png)

*도핑한 spiro-OMeTAD의 예입니다. 도펀트가 75.3 µL를 더하므로 최종 호스트 농도는 72.3 mg/mL가 아니라 67.24 mg/mL입니다.*

도펀트를 달지 않고 스톡 용액에서 피펫으로 넣는, 도핑된 정공·전자 수송층 용액을 계산합니다.

- **uL/mL** — 입력한 용매 부피 1 mL당 스톡의 µL입니다. 표준 조성이 이렇게 적혀 있으며, 만드는 부피에 맞춰 자동으로 환산됩니다.
- **mol%** — 호스트에 대한 비율입니다. 도핑 농도를 바꿔 볼 때 씁니다. 두 방식의 결과는 서로 맞습니다. 표준 spiro 조성을 어느 쪽으로 넣어도 차이는 0.03 µL 이내입니다.
- **mg/mL** — 용매 부피 1 mL당 도펀트 질량입니다.
- 스톡 농도는 라이브러리 값(ACN 속 Li-TFSI 520 mg/mL, ACN 속 FK209 300 mg/mL)이 기본이고, tBP처럼 그대로 넣는 액체는 밀도를 씁니다.
- 도펀트는 발표된 조성대로 용매 부피에 **더해집니다**. 요약에 최종 부피와 호스트 농도가 나옵니다.

표준 도핑 spiro-OMeTAD 용액(클로로벤젠에 72.3 mg/mL, 1 mL)은 Li-TFSI 17.5 µL, tBP 28.8 µL, FK209 29 µL로 그대로 재현됩니다. 이 밖에 FK209를 뺀 spiro-OMeTAD, 도핑한 PTAA(10 mg/mL), 도핑하지 않은 P3HT(15 mg/mL) 프리셋이 있습니다.

### 4. 환산과 희석 (Convert · Dilute)

![분자량, 농도 환산, 희석, 스톡 계산이 있는 환산과 희석 탭](docs/tools.png)

*계산기 네 가지입니다. 분자량, 농도 환산, 희석, 스톡으로 목표 용액 만들기가 있습니다.*

- 분자량 계산기 — `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`, `Pb(OAc)2·3H2O`, `PEAI` 같은 표기를 읽습니다.
- `mg/mL ↔ mol/L` 환산. 분자량은 라이브러리에서 가져올 수 있습니다.
- 희석 `C1V1 = C2V2` — 모르는 칸을 비워 두세요.
- 스톡으로 목표 용액 만들기. 1.5 M 스톡으로 1.2 M 용액 1 mL를 만들려면 스톡 0.8 mL와 용매 0.2 mL가 필요합니다.

### 5. 재료 라이브러리 (Material library)

![전구체의 화학식과 분자량을 나열한 재료 라이브러리 탭](docs/library.png)

*내장된 전구체와 분자량, 재료를 추가하는 입력란입니다.*

전구체, 용매, 유기 재료, 수송층 재료를 살펴보고 추가, 수정, 삭제합니다. 화학식을 넣으면 분자량이 계산되고, 용매의 밀도(g/mL)를 넣으면 부피와 함께 질량도 표시됩니다. `Save library.json`을 누르면 변경 내용이 저장됩니다.

## 계산 방법

```mermaid
flowchart LR
    U["탭의 입력값<br/>solution_calculator.py"] --> C["조성 계산 함수<br/>calc.py"]
    L["재료 라이브러리<br/>chem.py + library.json"] --> C
    F["화학식 해석과<br/>원자량<br/>chem.py"] --> L
    C --> R["표, 요약, 경고"]
    R --> X["Copy · CSV"]
    U --> J["조성 JSON"]
```

**페로브스카이트** (`perovskite_recipe`). 비율을 A = 1, B = 1, X = 3으로 맞춥니다. 농도 *c*, 부피 *V*일 때 화학식 단위의 양은 *n* = *c·V*입니다. 할로젠마다 B 자리에 배분한 만큼은 BX2(금속 하나에 할로젠 둘)로, 나머지는 AX로 넣습니다. 할로젠 셋 가운데 둘은 B 자리 염, 하나는 A 자리 염의 몫입니다. 입력한 백분율이 이 규칙에 어긋나면 배분을 옮기고 경고를 표시합니다.

```text
m(BX2)      = n · f_B · x_B(X) / 2 · (1 + excess/100) · M(BX2)
m(AX)       = n · f_A · x_A(X) · M(AX)
m(additive) = n · mol%/100 · M(additive)
V(solvent)  = V · ratio / sum of ratios
```

`f`는 금속이나 양이온의 자리 분율이고, `x_B + x_A`는 화학식 단위에 든 그 할로젠의 양입니다.

**손으로 확인한 예.** `Cs0.05FA0.79MA0.16Pb(I0.83Br0.17)3`, 1.2 M, 1 mL, 5% 과량, MACl 30 mol%이면 *n* = 1.2 mmol입니다. Br은 화학식 단위당 3 × 0.17 = 0.51이고 모두 PbBr2에서 옵니다. 그러면 B 자리에는 I가 2 − 0.51 = 1.49, A 자리에는 I가 1 들어갑니다.

| 성분 | 손 계산 | 프로그램 |
| --- | --- | ---: |
| PbI2 | 1.2 × 1.49/2 × 1.05 × 461.008 | 432.75 mg |
| PbBr2 | 1.2 × 0.51/2 × 1.05 × 367.008 | 117.92 mg |
| CsI | 1.2 × 0.05 × 259.809 | 15.59 mg |
| FAI | 1.2 × 0.79 × 171.969 | 163.03 mg |
| MAI | 1.2 × 0.16 × 158.970 | 30.52 mg |
| MACl | 1.2 × 0.30 × 67.516 | 24.31 mg |

한 번 더 확인할 수 있습니다. 과량과 첨가제가 없으면 염의 합은 *n*에 페로브스카이트의 분자량을 곱한 값이어야 합니다. 1.2 mmol × 611.319 g/mol = 733.58 mg이고, 프로그램의 합계와 같습니다.

**블렌드** (`opv_recipe`). *m*ᵢ = *c*(총 농도) · *V* · *w*ᵢ / Σ*w*이고, 개별 농도를 쓰면 *c*ᵢ · *V*입니다. 용매 부피는 *V*에서 첨가제 부피를 뺀 값입니다.

**수송층** (`transport_recipe`). 도펀트는 용매 부피 *V*에 더해집니다.

```text
uL/mL : volume = value · V             mass = volume · stock (or density)
mol%  : mass = n(host) · value/100 · M  volume = mass / stock (or density)
mg/mL : mass = value · V               volume = mass / stock (or density)
final host concentration = m(host) / (V + sum of dopant volumes)
```

표준 조성의 Li-TFSI라면 17.5 µL × 520 mg/mL = 9.10 mg = 0.0317 mmol이고, spiro-OMeTAD 0.0590 mmol의 53.7 mol%입니다.

**환산과 희석.** *c*(mol/L) = *c*(mg/mL) / *M*, *C*₁*V*₁ = *C*₂*V*₂입니다.

## 재료 라이브러리 내용

| 분류 | 항목 | 데이터 |
| --- | --- | --- |
| 전구체 (32) | PbI2, PbBr2, PbCl2, SnI2, SnBr2, SnCl2, GeI2. MA, FA, Cs, Rb, GA, PEA, BA, OA 할로젠화물. Pb(SCN)2, MASCN, KI, NH4Cl, NH4SCN, PbAc2·3H2O, CsAc, MDACl2 같은 첨가제 | 화학식 |
| 용매 (19) | DMF, DMSO, GBL, NMP, DMAc, 2-ME, ACN, IPA, 클로로벤젠, o-DCB, 클로로폼, 톨루엔, o-자일렌, 아니솔, THF, CS2. 첨가제 DIO, 1-CN, DPE | 화학식, 밀도 |
| 유기 태양전지 재료 (16) | 도너 P3HT, PM6, PM7, PTB7-Th, PBDB-T, D18, PTQ10. 억셉터 PC61BM, PC71BM, ICBA, Y6, L8-BO, BTP-eC9, ITIC, IT-4F. 그 밖에 PDINN | P3HT(반복 단위)와 풀러렌만 화학식 있음 |
| 수송층 (15) | spiro-OMeTAD, PTAA, P3HT, PEDOT:PSS, CuSCN, NiO. 도펀트 Li-TFSI, tBP, FK209, FK102. BCP, C60, SnO2, TiO2, ZnO | 정해진 것은 화학식. 도펀트는 스톡 농도나 밀도 |

**v1.1.1까지 내장 화학식 세 개가 틀렸고, v1.1.2에서 고쳤습니다.** 이전 버전에서 이 재료로 한 mol%나 몰농도 계산은 다시 하세요. 새 화학식은 PubChem에 실린 것이고, 분자량은 프로그램의 원자량으로 계산했습니다.

| 재료 | v1.1.1까지 (틀림) | v1.1.2부터 | 몰 단위로 계산한 질량의 오차 |
| --- | --- | --- | --- |
| MDACl2 (methylenediammonium dichloride) | C2H10N2Cl2, 133.02 g/mol | CH8N2Cl2, 118.99 g/mol | 11.8% 많게 나옴 |
| BCP (bathocuproine) | C20H16N2, 284.36 g/mol | C26H20N2, 360.46 g/mol | 21.1% 적게 나옴 |
| ICBA (indene-C60 bisadduct) | C78H14, 950.97 g/mol | C78H16, 952.99 g/mol | 0.2% 적게 나옴 |

**v1.1.1 이하에서 저장한 `library.json`에는 틀린 화학식이 그대로 들어 있습니다.** v1.1.2는 이 파일을 불러올 때 화학식을 고치고, 고친 재료를 창 아래 상태 표시줄에 알려 줍니다. **Save library.json**을 누르면 고친 내용이 파일에도 저장됩니다. 이 세 항목이 옛 화학식 그대로일 때만 바꾸며, 직접 추가하거나 수정한 재료는 건드리지 않습니다.

v1.1.1 이하에서는 직접 고치세요. Library 탭에서 재료를 골라(MDACl2는 *Precursors*, ICBA는 *OPV materials*, BCP는 *Transport layer*) 새 화학식을 넣고 **Add / Update**를 누릅니다. 세 개를 다 고친 뒤 **Save library.json**을 누르세요.

## 화학식 표기

- 겹친 괄호: `Cs0.05(FA0.83MA0.17)0.95Pb(I0.83Br0.17)3`
- 소수 아래첨자: `Cs0.05`
- 수화물: `Pb(OAc)2·3H2O` (`·`, `*`, `.`을 모두 씁니다)
- 약어: `MA`, `FA`, `GA`, `EA`, `PA`, `BA`, `OA`, `PEA`, `PMA`, `TBA`, `OAc`, `Me`, `Et`, `Ph`

## 파일과 내보내기

| 동작 | 파일 | 내용 |
| --- | --- | --- |
| **Copy** | 클립보드 | 표와 요약을 일반 텍스트로 복사. 실험 노트에 바로 붙일 수 있음 |
| **Export CSV** | `recipe.csv` | 반올림하지 않은 숫자의 표, 이어서 요약과 경고. 바이트 순서 표시가 있는 UTF-8이라 Excel에서 바로 열림 |
| **Save recipe / Load** | `.json` | 탭 하나의 입력값 전체. 결과는 들어 있지 않음 |
| **Save library.json** | `library.json` | 재료 목록 네 가지: `precursors`, `solvents`, `opv`, `transport` |

저장한 페로브스카이트 조성은 다음과 같습니다. 모든 값은 입력란의 글자 그대로 저장됩니다.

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

파일은 저장했던 탭에서 불러오세요. 어느 탭의 파일인지는 기록되지 않습니다.

설치한 프로그램은 `library.json`을 설정 폴더에 두고, 소스에서 실행한 프로그램은 `solution_calculator.py` 옆에 둡니다.

| 시스템 | 설정 폴더 |
| --- | --- |
| Windows | `%APPDATA%\Solution Preparation Calculator` |
| macOS | `~/Library/Application Support/Solution Preparation Calculator` |
| Linux | `~/.config/Solution Preparation Calculator` |

## Python에서 쓰기

`calc.py`와 `chem.py`에는 창도 tkinter도 필요 없습니다. 저장소 폴더에서 실행합니다.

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

`recipe.summary`와 `recipe.warnings`에는 표 아래에 나오는 글이 들어 있습니다. 계산할 수 없는 입력에는 `CalcError`가 발생합니다.

## 파일 구성

| 파일 | 역할 |
| --- | --- |
| `solution_calculator.py` | 화면(시작 파일) |
| `calc.py` | 계산 코드. 화면 없이 불러 쓸 수 있음 |
| `chem.py` | 화학식 해석, 분자량, 내장 재료 라이브러리 |
| `selfupdate.py` | GitHub 릴리스를 이용한 자동 업데이트(설치한 프로그램) |
| `packaging/` | PyInstaller 설정, Windows 설치 파일, macOS 디스크 이미지와 Linux 패키지 스크립트 |
| `tests/` | 내장 재료 라이브러리와 업데이트 기능의 테스트 |
| `docs/` | 설치 안내, 릴리스 노트, 화면 그림 |
| `library.json` | 직접 추가한 재료(Library 탭에서 저장하면 생김. 설치한 프로그램은 설정 폴더에 보관) |

## 테스트와 검증

```bash
python3 -m unittest discover -s tests
```

테스트 26개 가운데 17개는 업데이트 기능을 다룹니다. 나머지 9개는 내장 화학식과 분자량을 모두 PubChem과 대조하고, MDACl2 첨가제 한 가지의 질량과 옛 `library.json`의 틀린 화학식이 고쳐지는지를 확인합니다. 그 밖의 계산에는 단위 테스트가 없으며, 지속적 통합(CI)이 Windows, macOS, Linux에서 `--selftest`로 MAPbI3 조성 하나를 계산합니다. 위의 예는 원자량부터 손으로 다시 계산했고 모든 줄이 프로그램과 일치합니다. 실제로 달아서 만든 용액을 분석해 비교하지는 않았습니다.

## 가정과 한계

- 용매 부피는 용액 공정에서 흔히 하듯 **용질의 부피를 무시합니다**. 최종 부피가 정확해야 하면 부피 플라스크를 쓰세요.
- 페로브스카이트 농도는 **화학식 단위**, 즉 B 자리 금속의 몰농도입니다.
- 성분이 2 mg(블렌드는 1 mg)보다 적으면 경고가 나옵니다. 이 범위에서는 칭량 오차가 크므로 스톡 용액이 더 믿을 만합니다.
- 고분자와 비풀러렌 억셉터(PM6, Y6, ITIC …)에는 분자량이 없습니다. 블렌드는 질량 기준이기 때문입니다. 몰 단위 값이 필요하면 Library 탭에서 화학식을 넣거나 `library.json`의 항목에 `"mw"` 값을 넣으세요.
- 모든 재료를 순도 100%, 무수로 봅니다. 순도나 수분은 직접 보정하세요.
- 용해도, 안정성, 안전성은 확인하지 않습니다. 계산된다고 해서 반드시 녹는 것은 아닙니다.
- 밀도는 라이브러리의 고정값이며 온도 보정이 없습니다.
- 이전 버전에서 저장한 라이브러리는 업데이트한 뒤에도 그대로입니다. 저장된 파일이 내장 목록을 대신하기 때문입니다. [고친 화학식 세 개](#재료-라이브러리-내용)만 예외입니다. **Restore defaults**를 누르면 직접 추가한 재료가 빠진 내장 목록을 다시 불러옵니다. 계속 쓰려면 **Save library.json**을 누르세요.

## 문제 해결

- **첫 실행이 막힙니다.** [내려받기](#내려받기)의 *서명되지 않은 빌드*를 보세요.
- **소스에서 실행할 때 `No module named '_tkinter'`가 나옵니다.** Tk 없이 빌드된 Python입니다. [소스에서 실행](#소스에서-실행)을 보세요.
- **"The I allocation was adjusted automatically"가 나옵니다.** 입력한 백분율대로면 A 자리 양이온이 담을 수 있는 양보다 할로젠이 많습니다. 표에는 고친 배분이 나옵니다.
- **"No molar mass found for …"가 나옵니다.** 라이브러리에 없고 화학식으로도 읽히지 않는 이름입니다. Library 탭에서 화학식과 함께 추가하세요.
- **"mol% needs the molar mass of PTAA"가 나옵니다.** 고분자 호스트에는 분자량이 없습니다. 도펀트를 uL/mL나 mg/mL로 넣으세요.
- **추가한 재료가 다시 켜면 사라집니다.** 추가한 뒤 **Save library.json**을 누르세요.

## 라이선스와 인용

MIT — Copyright (c) 2026 Jongsu Lim. [LICENSE](LICENSE)를 보세요.

저작권 표시를 유지하면 자유롭게 사용, 수정, 재배포할 수 있습니다. 연구에 도움이 되었다면 인용해 주시면 감사하겠습니다.

```
H. Ji, J. Lim, K. Kim, J. Shin, S. Lee, J. Lee,
Solution Preparation Calculator for Perovskite and Organic Solar Cells,
v1.1.2 (2026). Zenodo. https://doi.org/10.5281/zenodo.25517161
```

DOI [10.5281/zenodo.23682461](https://doi.org/10.5281/zenodo.23682461)은 항상 보관된 최신 릴리스로 연결됩니다. 전체 메타데이터는 [CITATION.cff](CITATION.cff)에 있습니다.

## 문제 신고

[이슈](https://github.com/jongsu-king/perovskite-opv-solution-calculator/issues)에 버전, 운영체제, 입력값이나 저장한 조성 파일, 기대한 결과를 적어 주세요.
