# Hyperdynamics: transformations of realities

[FRAME] Hyperdynamics studies admissible variation, traversal, recurrence, and coupling of reality presentations. It is a field in its own right. Hyperphysics can instantiate its contracts for physically interpreted systems but does not own every kind of change.

## Change without a universal clock

A transition system is `D = (X, R, k)`, where `X` is a finite set of named states, `R subset X × X` is an explicitly declared step relation, and `k` assigns a named kind to each state. Identifiers and relations are dimensionless. A **step** denotes admissible transformation in this frame; it is not automatically a physical time increment, causal fact, ranked improvement, or proof of realizability.

A path is a finite sequence `x_0,...,x_n` whose adjacent pairs belong to `R`. The index `i` in `x_i` orders steps in that supplied path only. It does not order sempiternality or the four reality kinds. Cycles are allowed. Reachability includes the initial state by the empty path and computes the finite closure of explicit steps.

State kinds can be `base-reality`, `surreality`, `preality`, `areality`, or another explicitly named kind. No automatic transition connects different kinds. A cross-kind transition can be declared, but its declaration is an input assumption whose interpretation needs separate evidence. The module preserves the difference between “representable” and “realizable.”

## Lifting a path across presentations

A bridge `b` is a partial, single-valued map from source states to target states. `lift_path` requires `b` to cover every state in the supplied source path and requires each resulting adjacent pair `(b(x_i),b(x_(i+1)))` to be a declared target step. A successful lift proves this supplied path commutes with the bridge at each step.

[FRAME] If `b` preserves every source step in its domain and its domain covers every point in a source path, its image is a target path. This follows directly by applying the preservation hypothesis to each adjacent pair. The executable operation checks the supplied path, not all possible paths.

[FRAME] Endpoint mapping alone is insufficient. A bridge can map both endpoints to valid target states in reverse order while the target admits only a forward step. The negative control `test_endpoint_agreement_does_not_imply_path_preservation` rejects that case. An unavailable bridge is an error, not evidence that lifting is possible or impossible in every richer model.

## Where mechanisms enter

A Hypermechanics rule supplies a concrete guard and update. Hyperdynamics asks which paths those updates admit, which states they can reach, and which bridges preserve the resulting changes. A physically calibrated interpretation belongs to Hyperphysics. Hypergeometry can ask whether a transition preserves distance; Hypertopology can ask whether it preserves the selected continuity relation; neither property follows from mere reachability.

[FRAME] A proposed integration square consists of a source update `u`, target update `v`, and bridge `b`. Its obligation is `b(u(x)) = v(b(x))` wherever all three operations are defined and guards hold. Equality without domain and guard checks is insufficient. This module implements the corresponding step-preservation condition for finite relations; it does not synthesize `u`, `v`, or `b`.

## Sempiternal limit

`couple_paths` checks two separately legal paths at every paired position
against caller-supplied boundary tokens. It rejects mismatched lengths,
missing boundary declarations, and an intermediate disagreement even if the
endpoints agree. [FRAME] The paired index is a declared synchronization, not
physical time, causal direction, or a universal clock. A substantive boundary
map and its native justification remain [OPEN].

`assert_system_isomorphism` checks a complete bijection of finite state
carriers, equality of declared state kinds under it, and exact preservation
of **every** step in both directions. A bridge that preserves one supplied
path can still fail this stronger test by losing another branch or adding a
step. `coupled_product` constructs the exact paired-step system whose states
agree under caller-supplied boundary tokens; its explicit size bounds reject
unexamined truncation. Exact tokens can distinguish configurations which
coarse tokens identify. This loss is an observation-map fact, not proof that
the underlying structures or reality kinds are identical.

[FRAME] Paired product steps are a chosen lockstep comparison with no seconds,
rates, causal direction, or universal temporal order. A native law justifying
the pairing remains [OPEN].

Sempiternality is USER-STATED as always existing outside eternity. The existence of local paths inside selected presentations is compatible with declining to assign sempiternality a global time coordinate. This is a scoped modeling choice, not an external proof of that ontology. The layer labels remain unranked. Neither dreaming, imagining, nor possibility is modeled as a degraded physical state.

## Acceptance and research programme

[FRAME] Acceptance covers bounded carrier integrity, explicit kind assignment, finite cyclic reachability, partial bridge coverage, source path legality, target step preservation, and explicit cross-kind declarations. Operational bounds: 256 states, 4096 steps, and 4096 path positions. No transition rates, probabilities, continuous trajectories, or durations are inferred.

[OPEN] Define native generation of admissible steps and bridge laws from the foundational language before asserting [FORM]. Decide which changes preserve identity and which produce a new hyperform. Generalize to relational or multivalued bridges only with an explicit path-selection or existence contract.

[OPEN] An important next experiment is coupling two systems through a shared boundary and checking whether individually legal paths become jointly inconsistent. Synchronization and causality must be supplied rather than invented by the word “integration.”

[HYPER] Study persistent whole-form coherence across transformations of reality presentations and across their interpretive transformations. Neither finite reachability nor a passing lifted-path check establishes a law of all realities.
