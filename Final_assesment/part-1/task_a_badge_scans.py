"""Part 1 Task A: complete the two algorithm functions; presentation is supplied."""

from assessment_data import SCANS
from show_results import show_duplicates


def duplicate_badges_scan(records):
    early_ids = []
    repeat_ids = []
    for record in records:
        badge_id = record["badge_id"]
        if badge_id in early_ids and badge_id not in repeat_ids:
            repeat_ids.append(badge_id)
        early_ids.append(badge_id)

    return repeat_ids

    # The following lines are no longer needed and should be removed:
    # """Return each repeated badge ID once, in first-repeat order."""
    # TODO: Implement the direct-comparison reporting contract.
    # raise NotImplementedError("Complete the direct-comparison duplicate detector.")


def duplicate_badges_set(records):
    """Return the same ordered duplicate report using set membership."""
    # TODO: Implement the set-supported reporting contract.
    early_ids = set()
    repeat_ids = []
    for record in records:
        badge_id = record["badge_id"]
        if badge_id in early_ids and badge_id not in repeat_ids:
            repeat_ids.append(badge_id)
        early_ids.add(badge_id)

    return repeat_ids
    # raise NotImplementedError("Complete the set-supported duplicate detector.")


def main():
    """Show the same useful duplicate report from both approaches."""
    show_duplicates("BADGE SCAN REVIEW - DIRECT COMPARISON", duplicate_badges_scan(SCANS))
    show_duplicates("\nBADGE SCAN REVIEW - SET-SUPPORTED", duplicate_badges_set(SCANS))
    print("An ID is reported once, when its first repeat is encountered.")
    print("Badge ID defines identity; the person's name does not.")


if __name__ == "__main__":
    main()
