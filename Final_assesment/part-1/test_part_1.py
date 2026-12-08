"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy
from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []
    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)
    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    records = deepcopy(SCANS)
    before = deepcopy(records)
    expected = ["R204", "R101", "R330"]
    
    assert duplicate_badges_scan(records) == expected
    assert duplicate_badges_set(records) == expected
    assert records == before
    
    identity_records = [
        {"badge_id": "A", "name": "Same"},
        {"badge_id": "B", "name": "Same"},
        {"badge_id": "B", "name": "Changed"},
        {"badge_id": "A", "name": "Other"},
        {"badge_id": "B", "name": "Same"},
    ]
    expected_identity = ["B", "A"]
    
    assert duplicate_badges_scan(identity_records) == expected_identity
    assert duplicate_badges_set(identity_records) == expected_identity
    
    unique_records = [
        {"badge_id": "X", "name": "Same"},
        {"badge_id": "Y", "name": "Same"},
    ]

    assert duplicate_badges_scan(unique_records) == []
    assert duplicate_badges_set(unique_records) == []
    """Check badge identity, first-repeat order and unchanged input."""
    # Suggested: 4-6 logical test cases; combine assertions as useful.
    #raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_b_routes_and_closures():
    assert find_route(GRAPH, "Welcome", "Pickup") == [
        "Welcome",
        "Reception",
        "Shortcut",
        "Pickup"
    ]
    
    assert find_route(GRAPH, "Welcome", "Pickup", ["Shortcut"]) == [
        "Welcome",
        "Reception",
        "Hall",
        "Storage",
        "Pickup"
    ]
    
    assert find_route(
        GRAPH, "Welcome", "Pickup", ["Shortcut", "Storage"]
        ) == None
    """Check a normal route, a reroute and an unreachable goal."""
    # Suggested: 3 logical test cases; combine assertions as useful.
    #raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""
    graph_before = deepcopy(GRAPH)
    
    assert find_route(GRAPH, "Welcome", "Welcome") == ["Welcome"]
    assert find_route(GRAPH, "Welcome", "Annex") is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Welcome"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Pickup"]) is None
    assert find_route(GRAPH, "Welcome", "Welcome", ["Welcome"]) is None
    
    blocked = ["Shortcut"]
    blocked_before = deepcopy(blocked)
    route = find_route(GRAPH, "Welcome", "Pickup", blocked)
    
    assert route is not None
    assert all(b in GRAPH[a] for a, b in zip(route, route[1:]))
    assert all(node not in blocked for node in route)
    assert GRAPH == graph_before
    assert blocked == blocked_before
    

    # Suggested: 4-5 logical test cases; combine assertions as useful.
    #raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""
    top_two = rank_support(RESOURCES, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in top_two] == ["H01", "H03"]

    all_rows = rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES))
    assert [row["id"] for row in all_rows] == [
    "H01", "H03", "H04", "H05", "H02", "H06"
]

    h04 = next(row for row in all_rows if row["id"] == "H04")
    h05 = next(row for row in all_rows if row["id"] == "H05")
    assert h04["score"] == 3 / 5
    assert h05["score"] == 4 / 8

    reversed_rows = rank_support(
    list(reversed(RESOURCES)), PROFILE, WEIGHTS, len(RESOURCES)
)
    assert [row["id"] for row in reversed_rows[:2]] == ["H01", "H03"]
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    #raise NotImplementedError("Complete these tests using the task contracts and practice.")


def test_c_boundaries_and_preservation():
    resources_before = deepcopy(RESOURCES)
    profile_before = deepcopy(PROFILE)
    weights_before = deepcopy(WEIGHTS)

    assert rank_support(RESOURCES, PROFILE, WEIGHTS, 0) == []
    assert len(rank_support(RESOURCES, PROFILE, WEIGHTS, 20)) == len(RESOURCES)
    assert rank_support([], PROFILE, WEIGHTS, 5) == []

    tag_cases = [
        {"id": "M", "title": "Missing tags"},
        {"id": "N", "title": "None tags", "tags": None},
        {"id": "D", "title": "Duplicate tags", "tags": ["urgent", "urgent"]},
    ]
    tag_rows = rank_support(tag_cases, {"urgent"}, {"urgent": 3}, 3)
    by_id = {row["id"]: row for row in tag_rows}

    assert by_id["M"]["matched"] == []
    assert by_id["N"]["matched"] == []
    assert by_id["M"]["score"] == 0
    assert by_id["N"]["score"] == 0
    assert by_id["D"]["matched"] == ["urgent"]
    assert by_id["D"]["contributions"] == {"urgent": 3}
    assert by_id["D"]["union_weight"] == 3
    assert by_id["D"]["score"] == 1

    zero_union = rank_support(
        [{"id": "Z", "title": "Empty tags", "tags": []}], set(), {}, 1
    )
    assert zero_union[0]["union_weight"] == 0
    assert zero_union[0]["score"] == 0

    assert RESOURCES == resources_before
    assert PROFILE == profile_before
    assert WEIGHTS == weights_before
    """Check result limits, missing tags and unchanged source inputs."""
    # Suggested: 6-8 logical test cases; combine assertions as useful.
    #raise NotImplementedError("Complete these tests using the task contracts and practice.")


def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()
