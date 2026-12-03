# AL05: Filter, Sort, and Search Pipeline

Name: [John Elijah B. Ferrer]
My contribution: [individual]

## Run

Keep main.py, test_assignment.py, search_algorithms.py, ticket_data.py,
search_support.py, pipeline_support.py, ticket_display.py, and console_style.py together.

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Pipeline and Work Notes

- Pipeline: [picks open tickets that old -> sorting them out by days open -> sort a second copy by ID so i can search it. they all use the same ticket ]
- One request: [Picking out, sorting, and searching once for all 6 tickets which took about 6 comparisons and 5 moves]
- Repeated requests: [had to take the linear function and binary functions from Algo-04 to this assignment to sort things by ID which makes it faster ]
- Issued change: [within the minimum of 4 days, 4 tickets show up. at 7, 2 appear. by 8, none popped up. it rebuilt itself and the old results is gone]
- Copying/stability or debugging learning: [I sorted a copy of the list so the original stays the same. So binary search only works on a list sorted by the thing you search for, so searching it up by ID won't work at all.]

Short bullets are enough; traces/counts can stay in the console.

## Assistance

[Had Ai helping laying down the framework for coding in the docstrings i need for the program and helping me with fixing any typos i have.]

## Instructor Comments

### Quality Work
- Your insertion sort produces the expected age order, preserves the tie order, and displays the expected six comparisons and five right-shifts.
- Your pipeline creates separate age-ordered and ID-ordered views and rebuilds the selection for the changed threshold.

### Suggested Improvements
- Put the AL04 search functions and their imports in the required local `search_algorithms.py`, then import and use them from the pipeline.
- Make `test_assignment.py` call `assignment_checks()` before reporting success. Add checks for the search functions and run the test file itself; as written, its normal run prints success without executing the assertions.
- Rewrite the workload notes to distinguish sorting from searching: explain the setup and extra storage for a reusable ID view, why a single request may use a scan, and why views must be rebuilt after the threshold changes. Replace the unsupported claim that the copied search functions make sorting faster.
- Identify one AI suggestion you reviewed and a specific check you used to verify it.