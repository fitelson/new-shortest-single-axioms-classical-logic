# Reproducibility audit

Status: the paper-facing proof archive and the complete all-smaller-length
equational snapshot are assembled and checked. The long legacy
condensed-detachment enumerations were audited from their archived results and
were not rerun for this release.

**October 17 revision:** the CD C/f lower bound is unresolved. The original
weight-17 countermodel list has one blank entry, `CCCCCpqFrsCCspCtp` (F17),
and no definitive elimination certificate has been recovered. The 19-symbol
CD C/f axioms remain verified single axioms and shortest known, but are no
longer claimed to be proved shortest. This correction does not affect the
separate equational C/f result below. The candidate is being investigated by
Branden; no further automated search is to be launched as part of this revision.

## December 24, 2026 · Shorter condensed-detachment proofs (v1.3.0)

Eighteen condensed-detachment proofs in the [supplement](proofs/shortened_2026-12/README.md)
are shorter than in v1.2.0. The basis proofs fall from 633 to 598 derived steps
and the circle proofs from 427 to 378. CD Machine's proof checker accepts each
new derivation, and a Prover9 LADR-2009-11A replay derives exactly the same
lines up to variable renaming. The replay of circle leg 7 clears `back_subsume`.
The original certificates, the four equational proofs, the candidate lists and
the open shortestness questions are unchanged. The verification commands below
apply to both versions.

## December 19, 2026 · Shortened certificates (v1.2.0)

The [supplement](proofs/shortened_2026-12/README.md) pairs each original input
with a new replay of the same problem. We compared the premises and goals
of all 29 pairs and replayed the shortened proofs with the archived
LADR-2009-11A executable. The original inputs and outputs are unchanged.
The search for shorter proofs did not change the candidate lists or resolve
any open shortestness question.

Run `python3 tools/verify_shortened_2026_12.py --replay --jobs 2` from the
repository root on macOS ARM64. The verifier reads the seven circle axioms
from the original inputs. For each leg it checks both endpoints and excludes
the other five axioms up to variable renaming in the CD Machine derivation,
the saved Prover9 proof and the fresh replay. It checks zero new demodulators
and zero demodulation rewrites for the four equational proofs and compares
all 29 fresh proof lengths with the saved Prover9 lengths.

## Reference environment and historical provenance

The reference environment below applies to the newer implementation and
archived reference replays, not retroactively to every legacy output.
`legacy/walsh_search/` preserves the earlier source snapshot. Its C/N
generator excludes adjacent negations and retains most-general tautological
representatives with no fixed five-variable cap. The exact 2021 dependency
environment has not been reconstructed. Matrix assignments are recorded
historical evidence and individually checkable, not newly bulk re-verified.
The four CN20 exception outputs and the CN19 padding exception map explicitly
record Vampire 4.5.1 banners; only the newer 5.0.1 source release is vendored.

- Search code: this repository, based on upstream commit `3bc483d`.
- Reference prover: Vampire 5.0.1, release commit `1b13eaf`.
- Archived prover sources: the official `vampire.tar.gz` and
  `vampire-z3.tar.gz` release assets, preserved under
  `vendor/vampire-5.0.1/source/`, together with the automatic tagged-source
  snapshot.
- Candidate prover invocation:
  `--mode portfolio --schedule casc_sat --input_syntax tptp`.
- Default per-candidate limits: 10 seconds, 4096 MiB, one core.

A finite model, `SZS status CounterSatisfiable` or `Satisfiable`, or a
completed saturation with all non-redundant clauses discarded eliminates a
candidate.  A theorem or unsatisfiable result preserves the candidate as a
proved survivor.  A timeout, resource limit, `GaveUp`, or incomplete search
preserves it as unresolved.  This distinction is recorded in the survivor
ledger rather than inferred from an empty model file.

## Compatibility and accounting checks

All 17 tests passed for v1.3.0. They cover the candidate archive,
the exact prover version, all run-template parses, formula quantifier scope,
Vampire result classification, Vampire 5.0.1 constant definitions, and the
disjoint-counter reconciliation invariant, as well as exact headline lengths,
survivor normalization, JSON serialization, transactional form accounting,
late-model survivor reconciliation, and round-robin shard coverage.

Each standard run writes:

- `partial_run_saves/<NAME><LENGTH>.stats.json`, containing structural-form
  and candidate-instance counts plus disjoint elimination outcomes; and
- `Remaining/<NAME>/<NAME><LENGTH>Survivors.jsonl`, identifying each survivor
  as `proof` or `unresolved`.

For a completed clean run, the following counters must agree:

```
candidate_instances_generated
  = eliminated_by_target_truth_table
  + eliminated_by_cached_countermodels
  + eliminated_by_new_countermodels
  + eliminated_by_saturation
  + survivors_written
```

The real integration run `INSTRUMENTATION_CN5_FIXED_20260804` generated 12
candidates, eliminated 8 by the target truth table and 4 by completed
saturation, and reported `counters_reconcile: true`.

A two-shard integration run over that same CN length-5 space produced the same
6 structural forms, 12 candidate instances, 8 truth-table eliminations, and 4
saturation eliminations as the unsharded control.  The merger additionally
verified complete structural-form and candidate-instance coverage and no
duplicate survivor records.

Instrumentation exposed and repaired two failure modes in the legacy workflow.
First, interrupted runs could checkpoint a half-processed structural form;
statistics now commit only after the whole form completes.  Second, an
unresolved candidate was formerly written immediately even though a model
found later in the same form could refute it.  Survivor decisions are now
buffered until the structural form completes, so each generated candidate has
exactly one final classification.

## Stored and verified finite-model stock

The legacy finite-model stock was imported into the current format and every
model was checked both against a representative archived candidate and against
the target basis it refutes:

| Search | Verified unique models | Orders | Namespace | Import report |
|---|---:|---|---|---|
| CN | 1,011 | 2--5 | `REPRO_CN_V501` | `data/legacy_model_import_REPRO_CN_V501.json` |
| CF | 304 | 2--6 | `REPRO_CF_V501` | `data/legacy_model_import_REPRO_CF_V501.json` |
| CT | 297 | 2--6 | `REPRO_CT_V501` | `data/legacy_model_import_REPRO_CT_V501.json` |

Raw model outputs are retained in `CounterModels/<namespace>/`.  New Vampire
models are parsed and verified before being added, and model files are created
exclusively so parallel shards cannot overwrite one another.

Since `CounterModels/` is a Git-ignored working directory, the three imported
stocks are also stored in deterministic archives under `data/model_stocks/`.
Their manifest records SHA-256 digests and file counts;
`tools/restore_model_stocks.py` verifies those values and refuses conflicting
overwrites.

## Length convention and lower-bound commands

For condensed-detachment problems, target length counts connective, constant,
and variable occurrences in the formula; the assertion predicate `t` is not
counted.  For equational problems, target length counts every symbol occurrence
in both terms plus one occurrence of equality.  The audit script
`python3 tools/audit_lengths.py` separately checks the displayed axioms and the
lower-bound frontiers.  The exhaustive runs needed here are:

| Run | Lower-bound target | Structural forms | Candidate instances |
|---|---:|---:|---:|
| CN | 19 | 6,531,519 | 12,616,898,364 |
| CF | 17 | 1,430 | 135,602,610 |
| CT | 17 | 1,430 | 135,602,610 |
| BACF | 15 | 132 | 2,244,792 |
| BAAN | 19 | 852,036 | 2,416,921,652 |
| BAON | 19 | 852,036 | 2,416,921,652 |
| BACN | 16 | 41,834 | 21,764,418 |

The exact commands are:

```sh
python3 run.py CN_LOWER1 19 runs/cn_definition.json
python3 run.py CF_LOWER1 17 runs/cf_definition.json
python3 run.py CT_LOWER1 17 runs/ct_definition.json
python3 run.py BACF_LOWER1 15 runs/bacf_definition.json
python3 run.py BAAN_LOWER1 19 runs/baan_definition.json
python3 run.py BAON_LOWER1 19 runs/baon_definition.json
python3 run.py BACN_LOWER1 16 runs/bacn_definition.json
```

The manuscript now uses the generator's uniform convention: the displayed
equations have lengths 17, 20, 20, and 17 when equality counts once.  The
17-symbol $C/f$ equation has been verified as a shortest single axiom.  The
17-symbol $C/N$ equation is the shortest currently known in that signature;
the completed screens leave 7 unresolved candidates at weight 15 and 16 at
weight 16, so its shortestness remains conjectural. The historical independent
$A/N$ screens used the four-equation target and leave 12, 44, and 294 at
weights 17, 18, and 19; the $O/N$ screens leave 12, 44, and 295. The paper
uses the latter counts and their Boolean duals for its A/N claim, not the
older independent A/N classification. All other smaller lengths in the archived
search ranges have no survivors.

The exact per-shard statistics, survivor ledgers, aggregate manifest, and
checksums are under `results/equational_lower_bounds/`. The manifest covers
all 45 completed length runs: `C/f` at 5, 7, 9, 11, 13, and 15; `C/N` at
6--16; and `A/N` and `O/N` at 6--19. Every archived run has
`counters_reconcile=true` and full structural-form and candidate-instance
coverage. The snapshot contains 85 shard reports and 724 unresolved survivor
rows.

## Legacy baselines for comparison

Walsh's archived result stock predates Vampire 5.0.1 and is therefore a
comparison baseline, not the new reproduction itself.  The final general-filter
survivor files contain:

| Current run | Legacy label/file | Legacy survivors |
|---|---|---:|
| CN 21 | `CN21Results/.../CN_21_Remaining.txt` | 782 |
| CF 19 | `C019Results/.../C0_19_Remaining.txt` | 162 |
| CT 19 | `C119Results/.../C1_19_Remaning.txt` | 188 |

Here `C0` means the implication language whose constant is interpreted as
false, and `C1` the corresponding language whose constant is interpreted as
true.  `tools/compare_survivors.py` alpha-normalizes the current functional
TPTP formulas and legacy digit-variable Polish formulas before reporting the
intersection and both set differences.

There are no corresponding complete legacy survivor files in this result
stock for BACF, BAAN, BAON, or BACN.

## Lower-bound reproduction status

The equational all-smaller-length runs are complete and archived. The five
smallest `C/f` lengths ran as single shards; the other 40 length runs used two
disjoint structural-form shards. Every run's global structural-form and
candidate-instance totals agree with the sum of its completed shards. The
absence of unresolved `C/f` survivors at every admissible smaller length gives
the complete lower bound in that signature. The nonempty survivor sets in the
other three signatures prevent stronger shortestness claims.

For condensed detachment, the reported C/N weight-19 elimination and
weight-21 shortestness/search claims concern DN-free formulas with at most
six distinct variables. The lower bound combines the legacy eliminations
with the Appendix A argument; it is not an unrestricted shortestness claim.
The legacy enumerations allowed all variable identifications, so fresh
variables in their padding reduction are not restricted to six. A direct
six-variable frontier rerun alone would not justify that reduction.
The weight-19 evidence is now preserved in
`results/candidate_index/legacy/CD_CN19_from_CN21.tsv.gz`: 7,741,045
fresh-variable-padded CN21 rows, of which 7,740,968 have matrix assignments.
Its 77 exceptional rows link to 59 successful saved outputs and 18 named
tautological CN19 cases. The raw source contains 82,301,488 rows; its digest,
the extracted dataset's digest, counts, and mapping are in the legacy
manifest. This is static extraction, not a new enumeration or prover run.
The named working-file entry c1915 is not a tautology as transcribed and
is not counted among these 18 cases.

The completed C/o instance-level screen has four survivors: O4, O4[t:=s],
O5, and O5[t:=r]. Its reports and survivor ledgers are copied into the
candidate evidence directory. The Appendix B matrix eliminates both O5
cases; CD lifting reduces the other pair to O4. This is a representative
reduction, not uniqueness up to renaming. No saved O4-to-o derivation is claimed.
The C/f and C/o lower-bound
questions remain open because of F17 and O4, respectively. The original
C/f list has 723,664 countermodel assignments and one unresolved row;
its former blanket elimination claim is not retained. The very long legacy
enumerations were not rerun during the publication-archive audit.
The independent C weight-19 run authorized on October 17 was optional
replication. It was stopped at the authors' request after recovery of the
complete legacy evidence chain; its partial output is not used as a certificate.

The full matrix is machine-readable in
`runs/headline_reproduction_manifest.json`; `tools/run_headline_shards.py`
prints or executes those fourteen commands, appends per-shard logs, resumes
from transactional checkpoints, and merges only after both shards of a search
exit successfully.

Once an initial pair is merged, `tools/run_survivor_second_pass.py` applies a
survivor-only pass with a 10-second wall-clock limit, 6 cores, 32,000 MiB,
`casc_sat`, and `fmb_start_size=1`.  This stronger parallel envelope is kept
separate from the initial screen: it stores every raw Vampire result and writes
a resumable second-pass ledger without modifying the initial survivor file.

The large structural and instance counts above remain important: compatibility
tests alone do not constitute reproduction of a headline search. The archived
equational statistics now supply the corresponding complete run-level evidence
for all smaller lengths in those four signatures.
