"""[FRAME] Indexed transformations without assuming a universal temporal axis."""
from dataclasses import dataclass
import json


def _mapping(pairs):
    if type(pairs) is not tuple or len(pairs) > 4096:
        raise ValueError('expected a tuple of at most 4096 pairs')
    if any(type(pair) is not tuple or len(pair) != 2 or
           any(type(name) is not str or not name.strip() for name in pair) for pair in pairs):
        raise ValueError('expected pairs of names')
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError('duplicate mapping domain')
    return result


@dataclass(frozen=True)
class TransitionSystem:
    states: frozenset[str]
    steps: frozenset[tuple[str, str]]
    kind_of: tuple[tuple[str, str], ...]

    def __post_init__(self):
        if type(self.states) is not frozenset or len(self.states) > 256:
            raise ValueError('expected at most 256 states')
        if any(type(state) is not str or not state.strip() for state in self.states):
            raise ValueError('expected named states')
        if type(self.steps) is not frozenset or len(self.steps) > 4096:
            raise ValueError('expected at most 4096 steps')
        if any(type(pair) is not tuple or len(pair) != 2 or
               pair[0] not in self.states or pair[1] not in self.states for pair in self.steps):
            raise ValueError('step has invalid endpoints')
        if set(_mapping(self.kind_of)) != self.states:
            raise ValueError('every state needs exactly one kind assignment')


def reachable(system, start):
    if not isinstance(system, TransitionSystem):
        raise TypeError('expected a validated transition system')
    if start not in system.states:
        raise ValueError('unknown initial state')
    seen, pending = {start}, [start]
    while pending:
        current = pending.pop()
        for left, right in system.steps:
            if left == current and right not in seen:
                seen.add(right)
                pending.append(right)
    return frozenset(seen)


def _checked_path(system, path):
    if not isinstance(system, TransitionSystem):
        raise TypeError('expected a validated transition system')
    if type(path) is not tuple or not 1 <= len(path) <= 4096:
        raise ValueError('expected a path containing 1..4096 states')
    if any(point not in system.states for point in path):
        raise ValueError('source path leaves its state carrier')
    if any((a, b) not in system.steps for a, b in zip(path, path[1:])):
        raise ValueError('source path contains an undeclared step')


def lift_path(source, target, path, bridge):
    """Lift an explicitly supplied path through a partial, single-valued bridge."""
    _checked_path(source, path)
    if not isinstance(target, TransitionSystem):
        raise TypeError('expected validated transition systems')
    mapping = _mapping(bridge)
    if not set(mapping) <= source.states or not set(mapping.values()) <= target.states:
        raise ValueError('bridge endpoint outside a state carrier')
    if not set(path) <= set(mapping):
        raise ValueError('bridge does not cover this path')
    lifted = tuple(mapping[point] for point in path)
    if any((a, b) not in target.steps for a, b in zip(lifted, lifted[1:])):
        raise ValueError('bridge does not preserve the path steps')
    return lifted


def couple_paths(left, right, left_path, right_path, left_boundary, right_boundary):
    """Join two supplied paths under an explicit paired-position boundary rule.

    Paired positions are a caller-declared synchronization schedule, not a
    universal clock. Boundary tokens are opaque and carry no physical unit.
    """
    if type(left_path) is not tuple or type(right_path) is not tuple or len(left_path) != len(right_path):
        raise ValueError('coupled paths need the same number of paired positions')
    _checked_path(left, left_path)
    _checked_path(right, right_path)
    left_values, right_values = _mapping(left_boundary), _mapping(right_boundary)
    if not set(left_values) <= left.states or not set(right_values) <= right.states:
        raise ValueError('boundary map references unknown state')
    if not set(left_path) <= set(left_values) or not set(right_path) <= set(right_values):
        raise ValueError('boundary map does not cover a supplied path')
    for index, (a, b) in enumerate(zip(left_path, right_path)):
        if left_values[a] != right_values[b]:
            raise ValueError(f'boundary disagreement at paired position {index}')
    return tuple(zip(left_path, right_path))


def assert_system_isomorphism(source, target, bridge):
    """Check bijective, kind-preserving correspondence of every finite step."""
    if not isinstance(source, TransitionSystem) or not isinstance(target, TransitionSystem):
        raise TypeError('expected validated transition systems')
    mapping = _mapping(bridge)
    if set(mapping) != source.states or set(mapping.values()) != target.states or \
            len(mapping) != len(set(mapping.values())):
        raise ValueError('system bridge must be a bijection of complete carriers')
    source_kinds, target_kinds = dict(source.kind_of), dict(target.kind_of)
    if any(source_kinds[name] != target_kinds[mapping[name]] for name in source.states):
        raise ValueError('system bridge changes a declared state kind')
    if frozenset((mapping[a], mapping[b]) for a, b in source.steps) != target.steps:
        raise ValueError('system bridge does not preserve the exact step relation')
    return True


def paired_state(left, right):
    """Injectively encode a pair of opaque state names for the finite product."""
    if any(type(name) is not str or not name.strip() for name in (left, right)):
        raise ValueError('paired state requires two names')
    return json.dumps([left, right], separators=(',', ':'), ensure_ascii=False)


def coupled_product(left, right, left_boundary, right_boundary):
    """Exact lockstep product restricted by explicit boundary-token equality.

    Lockstep is a caller-selected comparison, not physical simultaneity.
    A coarse boundary can hide differences; inspect the chosen token map.
    """
    if not isinstance(left, TransitionSystem) or not isinstance(right, TransitionSystem):
        raise TypeError('expected validated transition systems')
    left_values, right_values = _mapping(left_boundary), _mapping(right_boundary)
    if set(left_values) != left.states or set(right_values) != right.states:
        raise ValueError('boundary maps must cover both complete state carriers')
    if len(left.states) * len(right.states) > 4096:
        raise ValueError('coupled product candidate bound exceeded')
    pairs = {(a, b): paired_state(a, b) for a in left.states for b in right.states
             if left_values[a] == right_values[b]}
    if len(pairs) > 256:
        raise ValueError('coupled product state bound exceeded')
    steps = set()
    for a, a_next in left.steps:
        for b, b_next in right.steps:
            if (a, b) in pairs and (a_next, b_next) in pairs:
                steps.add((pairs[(a, b)], pairs[(a_next, b_next)]))
                if len(steps) > 4096:
                    raise ValueError('coupled product step bound exceeded')
    return TransitionSystem(
        frozenset(pairs.values()), frozenset(steps),
        tuple((name, 'paired-configuration') for name in sorted(pairs.values())),
    )
