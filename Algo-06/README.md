# AL06: Nested Data — Recursion and Iteration

Name: [John Elijah B. Ferrer]
Chosen application: [inventory]
My contribution: [brief note; individual assignment]

## Run

Keep main.py, test_assignment.py, scenario_data.py, record_support.py,
record_display.py, and console_style.py together.

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Rule and Work Notes

- Useful result/rule: [it was totaled around 25 usable items in this program. any damaged items and empty groups don't count as they don't add to anything here. ]
- Comparison/learning: [Honestly, when started to code this program, it felt like i was making one of those porcelain russian egg figures when the program handles it's calculations.]

Reflections:
me coding in this project helped me understand how the function would grab the amount then stacks them together to create the final total results. 


## Assistance

[had Ai to help me figure out certain functions work, explained them to me in beginner terms, and helped me scan for bugs and helping on how to patch them.]

## Instructor Comments

### Quality Work
- Your recursive and explicit-stack implementations both produce the expected total of 25 usable items for the selected inventory scenario.
- The displayed report identifies the inclusion rule and units, and the test script passes its current checks.

### Suggested Improvements
- Extend your tests so both functions are checked on small included/excluded entries, empty and nested groups, unchanged input, and malformed records whose status would otherwise exclude them. Most of the current small-fixture checks exercise only `recursive_total`.
- Rename `test.py` to the required `test_assignment.py` and verify the README's run commands from the assignment folder.
- In your existing learning notes, explain how recursive calls combine child totals and how the explicit stack visits pending records. Replace the metaphor with one concrete example of which nested entries contribute and why; identify your individual contribution and what you checked after AI help.