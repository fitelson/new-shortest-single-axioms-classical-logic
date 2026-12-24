# Shortened proofs for the 29 archived problems

This directory holds our shortest proof so far of each problem in
[v1.1.0](https://doi.org/10.5281/zenodo.23443554). Version 1.2.0 shortened
all 29. Version 1.3.0 shortens 18 of the 25 condensed-detachment proofs
again: 12 of the 18 basis proofs and six of the seven circle proofs. The
other 11 proofs are unchanged from v1.2.0. The proofs replaced here remain
in [v1.2.0](https://doi.org/10.5281/zenodo.25432134), and the [original
certificates](../official/prover9/) are unchanged. All replay pairs use
the same premises and goals. Only the proof lengths are at issue here.
We make no claim that any of these proofs has minimum length.

## Verification

Run these commands from the repository root. The first checks the 88
checksums, original and shortened problem statements, saved Prover9 outputs
and circle proofs. The second also runs
all 29 shortened inputs using the bundled macOS ARM64 Prover9 2009-11A
executable and compares the resulting lengths with the saved lengths.

```sh
python3 tools/verify_shortened_2026_12.py
python3 tools/verify_shortened_2026_12.py --replay --jobs 2
```

The [CD Machine derivations](cd_machine/) cover the 18 basis proofs and
seven C/N circle legs. For the 18 proofs new in v1.3.0, the lines derived
in the Prover9 replay are exactly the lines of the CD Machine derivation,
up to variable renaming. The replay of circle leg 7 turns off back
subsumption, since Prover9 otherwise deletes one of the 45 lines when it
derives a more general formula. The inference rule is the same.
Each leg excludes the other five distinguished
21-symbol axioms up to variable renaming. The four [Paramod Machine
derivations](paramod_machine/) use pure paramodulation. Their Prover9
replays report zero new demodulators and zero demodulation rewrites.
`E_AN` is the separate four-equation A/N problem from the earlier draft.

## Reading the tables

A **derived step** is a condensed detachment or a positive paramodulation.
We count each derived line once within its proof. **P9** is Prover9's
reported proof length, which also counts lines such as input clauses and
denials. **Lvl** and **Max Wt** give the reported proof level and maximum
clause weight. The weight column refers to v1.3.0. Bold entries in the
three lower tables are new in v1.3.0. The circle baseline is
778 derived steps in the original Prover9 replays. The original CD Machine
derivations used 800 steps, as recorded in the [canonical inventory](../official/prover9/README.md#wos-pure-cn-circle).
The [replay directory](prover9/) contains each input and its matching
output side by side.

## Summary of reductions

Reductions are measured from v1.1.0.

| Suite | Count | `v1.1.0` Derived | `v1.2.0` Derived | `v1.3.0` Derived | Δ Derived (%) | `v1.1.0` P9 | `v1.2.0` P9 | `v1.3.0` P9 | Δ P9 (%) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CD basis proofs (`A01`–`A18`) | 18 | 1063 | 633 | **598** | -465 (-43.7%) | 1153 | 723 | **688** | -465 (-40.3%) |
| Wos-pure C/N circle (1–7) | 7 | 778 | 427 | **378** | -400 (-51.4%) | 813 | 462 | **413** | -400 (-49.2%) |
| Equational proofs (`E_AN`, `E_Cf`, `E_CN`, `E_ON`) | 4 | 523 | 251 | **251** | -272 (-52.0%) | 546 | 273 | **273** | -273 (-50.0%) |
| **Total** | **29** | **2364** | **1311** | **1227** | **-1137 (-48.1%)** | **2512** | **1458** | **1374** | **-1138 (-45.3%)** |

## Condensed-Detachment Basis Proofs (`A01`–`A18`)

| Label | Sig | `v1.1.0` Derived | `v1.2.0` Derived | `v1.3.0` Derived | `v1.1.0` P9 | `v1.2.0` P9 | `v1.3.0` P9 | `v1.1.0` Lvl | `v1.3.0` Lvl | Max Wt | Replay |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `A01` | CN | 40 | 34 | 34 | 45 | 39 | 39 | 23 | 25 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A01.in) · [output](prover9/condensed_detachment/CN/A01.out) |
| `A02` | CN | 186 | 74 | **69** | 191 | 79 | 74 | 90 | 51 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A02.in) · [output](prover9/condensed_detachment/CN/A02.out) |
| `A03` | CN | 195 | 75 | **73** | 200 | 80 | 78 | 57 | 57 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A03.in) · [output](prover9/condensed_detachment/CN/A03.out) |
| `A04` | CN | 49 | 37 | **35** | 54 | 42 | 40 | 27 | 30 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A04.in) · [output](prover9/condensed_detachment/CN/A04.out) |
| `A05` | CN | 37 | 26 | **21** | 42 | 31 | 26 | 23 | 16 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A05.in) · [output](prover9/condensed_detachment/CN/A05.out) |
| `A06` | CN | 49 | 39 | 39 | 54 | 44 | 44 | 26 | 28 | 26 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/A06.in) · [output](prover9/condensed_detachment/CN/A06.out) |
| `A07` | Cf | 23 | 19 | 19 | 28 | 24 | 24 | 12 | 17 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A07.in) · [output](prover9/condensed_detachment/Cf/A07.out) |
| `A08` | Cf | 62 | 33 | 33 | 67 | 38 | 38 | 30 | 27 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A08.in) · [output](prover9/condensed_detachment/Cf/A08.out) |
| `A09` | Cf | 44 | 33 | 33 | 49 | 38 | 38 | 27 | 23 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A09.in) · [output](prover9/condensed_detachment/Cf/A09.out) |
| `A10` | Cf | 33 | 22 | **19** | 38 | 27 | 24 | 15 | 14 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A10.in) · [output](prover9/condensed_detachment/Cf/A10.out) |
| `A11` | Cf | 38 | 22 | **21** | 43 | 27 | 26 | 22 | 20 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A11.in) · [output](prover9/condensed_detachment/Cf/A11.out) |
| `A12` | Cf | 31 | 28 | 28 | 36 | 33 | 33 | 22 | 24 | 30 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Cf/A12.in) · [output](prover9/condensed_detachment/Cf/A12.out) |
| `A13` | Co | 22 | 20 | **19** | 27 | 25 | 24 | 15 | 17 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A13.in) · [output](prover9/condensed_detachment/Co/A13.out) |
| `A14` | Co | 61 | 40 | **32** | 66 | 45 | 37 | 31 | 25 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A14.in) · [output](prover9/condensed_detachment/Co/A14.out) |
| `A15` | Co | 51 | 40 | **35** | 56 | 45 | 40 | 24 | 30 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A15.in) · [output](prover9/condensed_detachment/Co/A15.out) |
| `A16` | Co | 38 | 35 | **34** | 43 | 40 | 39 | 30 | 24 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A16.in) · [output](prover9/condensed_detachment/Co/A16.out) |
| `A17` | Co | 41 | 29 | **28** | 46 | 34 | 33 | 20 | 21 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A17.in) · [output](prover9/condensed_detachment/Co/A17.out) |
| `A18` | Co | 63 | 27 | **26** | 68 | 32 | 31 | 24 | 18 | 16 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/Co/A18.in) · [output](prover9/condensed_detachment/Co/A18.out) |

## Wos-Pure C/N Circle (legs 1–7)

| Leg | Source to target | `v1.1.0` Derived | `v1.2.0` Derived | `v1.3.0` Derived | `v1.1.0` P9 | `v1.2.0` P9 | `v1.3.0` P9 | `v1.1.0` Lvl | `v1.3.0` Lvl | Max Wt | Replay |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Meredith to cand65 | 89 | 57 | **56** | 94 | 62 | 61 | 41 | 40 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_1.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_1.out) |
| 2 | cand65 to cand112 | 76 | 42 | 42 | 81 | 47 | 47 | 41 | 33 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_2.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_2.out) |
| 3 | cand112 to cand79 | 80 | 50 | **48** | 85 | 55 | 53 | 39 | 33 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_3.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_3.out) |
| 4 | cand79 to cand44 | 88 | 41 | **35** | 93 | 46 | 40 | 34 | 26 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_4.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_4.out) |
| 5 | cand44 to cand8 | 194 | 88 | **84** | 199 | 93 | 89 | 76 | 67 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_5.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_5.out) |
| 6 | cand8 to cand121 | 186 | 101 | **68** | 191 | 106 | 73 | 99 | 51 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_6.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_6.out) |
| 7 | cand121 to Meredith | 65 | 48 | **45** | 70 | 53 | 50 | 37 | 41 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/condensed_detachment/CN/wos_pure_circle_CN_7.in) · [output](prover9/condensed_detachment/CN/wos_pure_circle_CN_7.out) |

## Equational proofs by pure paramodulation

| Label | Sig | `v1.1.0` Derived | `v1.2.0` Derived | `v1.3.0` Derived | `v1.1.0` P9 | `v1.2.0` P9 | `v1.3.0` P9 | `v1.1.0` Lvl | `v1.3.0` Lvl | Max Wt | Replay |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `E_AN` | A/N | 96 | 56 | 56 | 103 | 63 | 63 | 32 | 41 | 36 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/equational/AN/E_AN.in) · [output](prover9/equational/AN/E_AN.out) |
| `E_Cf` | C/f | 71 | 57 | 57 | 77 | 62 | 62 | 48 | 46 | 22 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/equational/Cf/E_Cf.in) · [output](prover9/equational/Cf/E_Cf.out) |
| `E_CN` | C/N | 170 | 52 | 52 | 175 | 57 | 57 | 88 | 44 | 21 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/equational/CN/E_CN.in) · [output](prover9/equational/CN/E_CN.out) |
| `E_ON` | O/N | 186 | 86 | 86 | 191 | 91 | 91 | 74 | 58 | 24 | [input](https://github.com/fitelson/new-shortest-single-axioms-classical-logic/blob/v1.3.0/proofs/shortened_2026-12/prover9/equational/ON/E_ON.in) · [output](prover9/equational/ON/E_ON.out) |
