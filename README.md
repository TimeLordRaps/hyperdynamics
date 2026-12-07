# Hyperdynamics

Admissible transformations, paths, recurrence, and coupling of realities. The executable frame explores finite transitions and lifts paths across explicit bridges without introducing a universal time coordinate.

This is a separate local field repository created on 2026-09-26. It contains a proposed **[FRAME]** and independently refutable finite examples. It is not a completed native formal theory, empirical model, published release, or deployed site.

Read [the field specification](FIELD_SPEC.md) for definitions, equations, distinctions, proof obligations, and counterexamples. The executable module is [hyperdynamics.py](hyperdynamics.py); [tests](tests) cover path lifting and explicit boundary coupling. [FIELD.json](FIELD.json) describes this field to Hyperstratum. It is a local integration descriptor, **not** a Verifier Standard manifest or receipt.

Full-system isomorphism now checks every finite state and step in both
directions; `coupled_product` exposes what exact and coarse boundary maps
respectively preserve or forget. These are declared comparison frames, not
a universal clock or a native law of realities.

## Classification

| Tag | Scope in this repository |
|---|---|
| [FORM] | Reserved for an explicitly grounded formal derivation; none is claimed here. |
| [FRAME] | The stated finite assumptions, their executable interpretations, and conditional results. |
| [OPEN] | Unresolved native derivations, interpretation seams, and further proof obligations. |
| [HYPER] | Proposed cross-level research directions, not established conclusions. |

The native symbols `□`, `~~`, `=~`, `==` and L0 ground, L1 relations, L2 operations, L3 ordinatics conventions are not replaced or redefined by the Python example. The source grounding gap stays explicit.

## Run the bounded full suite

Python 3.12 or later is the current tested environment; only the standard library is used.

```powershell
python -u validate.py
```

The supervisor streams named test outcomes and writes [validation/latest.json](validation/latest.json) and [validation/latest.log](validation/latest.log). It enforces a 20-second overall deadline and records source fingerprints. Standard-library unittest has no per-test process isolation or automatic hung-test stack dump; this limit is disclosed in the evidence. The current suite spawns no child jobs. Raw reproduction is `python -u -m unittest discover -s tests -v`; use the supervisor to retain its deadline.

## Field relationships and provenance

[Hyperstratum](https://github.com/TimeLordRaps/hyperstratum) owns shared vocabulary and integration mechanics. [Hyperethics](https://github.com/TimeLordRaps/hyperethics) supplies the inspected source reality-kind vocabulary. [PROVENANCE.md](PROVENANCE.md) records exact inspected source coordinates and the user-declared sempiternality boundary.

The five distinct field roles are Hypergeometry (placement), Hypertopology (nearness), Hyperstructure (composition), Hyperdynamics (admissible variation), and Hypermechanics (rule realization). Hyperphysics studies physically interpreted instances; it does not subsume those fields.

Verifier Standard (VSTD: bounded computational-claim evidence, with no physical unit) compatibility targets the local Verifier 2.0.0 release candidate through Hyperstratum's actual inspected adapter. Local test evidence does not establish VSTD conformance. `verifier_status` remains `NOT_CHECKED` until an actual contract check runs against pinned implementation and inputs. ClaimGarden publication and hosting are separate future gates.

[AGENT_HANDOFF.md](AGENT_HANDOFF.md) records continuity; [TECHNICAL_DEBT.md](TECHNICAL_DEBT.md) records remaining obligations. No license grant, remote repository, commit, package release, or publication is implied by local creation.

[![Sponsor TimeLordRaps](https://img.shields.io/badge/Sponsor-TimeLordRaps-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/TimeLordRaps)
