"""Exhaustive short first paths on a square cut out of the lattice."""

from itertools import permutations, product

# Edges of the square in cyclic order. Each vertex has killing edges too.
neighbors = [(1, 3), (0, 2), (1, 3), (2, 0)]


def paths(site, depth=2):
    # -1 is killing, -2 is a sleep attempt. End with one or the other.
    yield (site, -1)
    if site:
        yield (site, -2)
    if depth:
        for target in neighbors[site]:
            for rest in paths(target, depth - 1):
                yield (site,) + rest


def good(path, chain):
    vertices = (0,) + chain
    for i, site in enumerate(vertices):
        others = set(chain) - {site}
        allowed = set(vertices[i + 1:i + 2])
        if set(path[site]) & others != allowed:
            return False
    if 0 not in path[chain[-1]] or any(0 in path[v] for v in chain[:-1]):
        return False

    exterior = set(path) - set(vertices)
    first = path[0].index(chain[0])
    if len(chain) > 1 and 0 in path[0][first:]:
        return False
    last_return = max(i for i in range(first) if path[0][i] == 0)
    if exterior & set(path[0][:last_return]):
        return False

    # Transitive closure through occupied exterior vertices.
    pending = exterior.intersection(set().union(*(path[v] for v in vertices)))
    seen = set()
    while pending:
        v = pending.pop()
        seen.add(v)
        if set(vertices) & set(path[v]):
            return False
        pending.update(exterior.intersection(path[v]) - seen)
    return True


def simulate(path, reverse):
    # For paths ending in an ineffective sleep (or woken a second time),
    # choose fresh jumps along a shortest route to zero, then killing.
    position = {v: v for v in path}
    awake = {0}
    next_index = {v: 1 for v in path}
    priority = {0}
    types = {v: [] for v in path}
    key = max if reverse else min
    while awake:
        at_zero = {v for v in awake if position[v] == 0}
        waiting = None
        if at_zero and len(awake) > 1:
            waiting = 0 if 0 in priority & at_zero else key(
                priority & at_zero or at_zero)
        choices = awake - {waiting}
        v = 0 if 0 in priority & choices else key(priority & choices or choices)
        site = position[v]
        first = next_index[v] < len(path[v])
        if first:
            target = path[v][next_index[v]]
            next_index[v] += 1
        else:
            target = [-1, 0, 1, 0][site]
        if site == 0 and first:
            assert v in priority or v != 0
            assert len(awake) == 1 or len(at_zero) > 1
            types[v].append((v in priority, len(at_zero) > 1))
        if target < 0:
            priority.discard(v)
            if target == -1:
                del position[v]
                awake.remove(v)
            elif list(position.values()).count(site) == 1:
                awake.remove(v)
            continue
        position[v] = target
        for other in set(position) - awake:
            if position[other] == target:
                awake.add(other)
                if v in priority and next_index[other] == 1:
                    priority.add(other)
    return types


def check():
    visited = 0
    witnesses = {}
    for events in product(paths(0), *([None, *paths(v)] for v in range(1, 4))):
        path = {v: steps for v, steps in enumerate(events) if steps}
        vertices = set(path) - {0}
        chains = [chain for size in range(1, len(path))
                  for chain in permutations(vertices, size) if good(path, chain)]
        visited += 1
        assert len(chains) <= 1
        if not chains:
            continue
        chain = chains[0]
        company = 0 in path[0][path[0].index(chain[0]):]
        category = (len(chain), company)
        witnesses[category] = witnesses.get(category, 0) + 1
        endpoint = chain[-1]
        for reverse in [False, True]:
            types = simulate(path, reverse)
            assert types[0] == [(True, False)] * path[0].count(0)
            assert types[endpoint] == [(True, company)] * path[endpoint].count(0)
    assert set(witnesses) == {(1, True), (1, False), (2, False), (3, False)}
    print("path assignments", visited)
    for (length, company), count in sorted(witnesses.items()):
        print("sleepers", length, "company", company, "assignments", count)


if __name__ == "__main__":
    check()
