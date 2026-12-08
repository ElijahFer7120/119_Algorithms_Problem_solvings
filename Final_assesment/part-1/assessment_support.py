"""Part 1 support-function shells; practice implementations may be reused."""

from math import isfinite


def tags_for(resource):
    """Return distinct tags; missing or None tags mean an empty set."""
    tags = resource.get("tags")
    if tags is None:
        return set()
    return set(tags)
    # TODO: Complete or adapt the corresponding practice helper.
    #raise NotImplementedError("Complete tags_for.")


def validate_weights(weights):
    """Reject nonnumeric, Boolean, negative or nonfinite weights with ValueError."""
    for value in weights.values():
        if type(value) not in (int, float):
            raise ValueError(f"Invalid weight: {value}")
        if not isfinite(value) or value < 0:
            raise ValueError(f"Invalid weight: {value}")
        
    # TODO: Complete or adapt the corresponding practice helper.
    #raise NotImplementedError("Complete validate_weights.")


def require_limit(k):
    """Require a nonnegative integer limit, excluding Booleans; otherwise raise ValueError."""
    if type(k) is not int or k < 0:
        raise ValueError(f"Invalid limit: {k}")
    # TODO: Complete or adapt the corresponding practice helper.
    #raise NotImplementedError("Complete require_limit.")


def validate_route_request(graph, start, goal, blocked):
    """Reject unknown endpoints, blocked names or adjacency references with ValueError."""
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            if neighbor not in graph:
                raise ValueError(f"Unknown adjacency reference: {neighbor!r} reference by {node!r}")
            
        if start not in graph:
            raise ValueError(f"unknown start node: {start}")
        if goal not in graph:
            raise ValueError(f"unknown goal node: {goal}")
        
        for node in blocked:
            if node not in graph:
                raise ValueError(f"unknown blocked node: {node}")
    # TODO: Complete or adapt the corresponding practice helper.
    #raise NotImplementedError("Complete validate_route_request.")
