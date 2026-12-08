# Final Part 1 - Applied Algorithm Solutions

Name: [John Elijah B. Ferrer]

## Run

```powershell
python task_a_badge_scans.py
python task_b_service_routes.py
python task_c_support_ranking.py
python test_part_1.py
```

## Work Notes

- A - Comparison: [the first method (list) finds the IDs that appears multiple times by checking a lis then returns each duped ones, while the other (set) methods scans faster than the first one and checks whether the ID has been seen. the list method is simple but slow, while the set method is faster but consumes a lot of memories in the process  ]
- B - Route: [this task optimize on which node has the shortest edge for quick travels. but it does not include the blocked nodes with it.]
- C - Repair: [i changed string from line 30 from profile tags to union. i checked it by using the profile tag version of the code and then running it, and doing the same thing but with the union version ]
- C - Limit: [it only checks the numbers on the tags and it's calculations rather than the quality of the subject itself]
- Debugging/testing: [i run task a first which works fine, then i had a problem with running b and c with giving me an error. then i found out that i need to fill out the assessment_support.py file to progress and managed to fill out and fix the problem ]

Keep these brief in your own words. Include any additional assumption needed to
understand your work; detailed results stay in the app/tests.

## Assistance

[I had AI to explain what each concepts are doing in the tasks that are given and what they all do in them. it also suggested me certain strings of code as I type them out, which i either added or rejected as some of them weren't necessary to the code]

## Instructor Comments

### Quality Work

- The task applications and your complete test file run successfully. Your tests check badge identity and repeat order, route closures and boundaries, and independent weighted-ranking results.
- You corrected Task C to score against the union of profile and resource tags and verified the independent H04 and H05 scores.
- You identified that unfinished support helpers were blocking Tasks B and C, completed them, and then ran the tasks and tests.

### Suggested Improvements

- In Task A's set-based method, use a second set to track IDs already reported. `repeat_ids` is currently a list, so checking whether an ID was reported can still require a scan and weakens the set method's efficiency.
- Task B finds a route with the fewest connections; it does not choose the shortest edge or establish quickest travel. Also handle an empty graph in `validate_route_request`: unknown endpoints currently pass validation when the graph has no nodes.
- Your AI note says it explained "concepts" but does not name which ones. Specify only the concepts AI actually helped explain—for example, Task A's earlier-record comparison versus set membership and their time/space tradeoff; Task B's FIFO BFS, first-parent tracking and fewest-hop objective; or Task C's weighted matched-tag numerator, union denominator and top-k ordering. Say what you checked and which suggestions you changed or rejected.
- Make the README reasoning more precise: describe Task C's score as matched-tag weight divided by union-tag weight, and explain that a high tag score measures tag overlap, not resource quality or successful resolution.
