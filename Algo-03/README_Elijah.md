# AL03: Ticket Registry, Queue, and Undo

Name: [John Elijah B. Ferrer]
Partners: [Mark Beckens, Sarah Imhoff]
Shared repository: [https://github.com/ElijahFer7120/ALGO_AL03_PROJECT_MARK_ELI_SARAH.git]
My contribution: [coding in stuff for monday]

## Run

Keep main.py, test_assignment.py, ticket_data.py, ticket_display.py,
console_style.py, and any other imported modules together.

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

## Operation Comparison

One short reason per row is enough. Compare list and dictionary behavior;
do not implement every operation twice or maintain two live stores.

| Operation | Representation fit / reason |
| --- | --- |
| Find one ticket by ID | [a list uses an O(n) when scanning stuff, while a dictionary scans with O(1) to find the ID] |
| Update one ticket's priority | [ the list scans the first bit in O(n), while a dictionary, using O(1) locates the ticket and possibly updates it ]   |
| Select tickets in a category | [in a set, Ids are put into a list of category and showing which Ids are in a certain category, it makes things easier to look at what category each IDs are in rather going through the entire database and doesn't alter anything inside of it. ] |

## Work Notes and Reflections

Append brief observations, debugging challenges, changes, and learnings.

- Processing and undo: once it processes T301 and then T302 complete it in order of arrival, it goes into a waitng queue and the rest stays the same 
- Contract or snapshot learning: the program registry function holds a copy of the supplied records and it makes sure that every list or dictionary are updated for anything new added to it. 

These can be short bullets, not an essay or separate evidence document.

## Assistance

got help from github copilot with assisting me with coding and fixing certain issues and explain some concept i couldn't understand

## Instructor Comments

### Quality Work
- Your registry, queue, and undo logic use appropriate structures, and the focused test suite passed.
- Your application demonstrates processing, undo, queue repair, cancellation, and saved-versus-live category results.

### Suggested Improvements
- Review `v2/Demos/Week_03/Demo_01_Inventory_Representations`: explain why your category filter scans registry records and returns matching copies, while the supported-category set is for membership checks. Correct the comparison row so it describes the representation your code actually uses.
- Use `v2/Demos/Week_03/Demo_02_Checkout_Queue_and_Undo` to trace T301 and T302: predict the FIFO processing order, then explain why undo restores T302 to the front and preserves its priority change. Use `v2/Demos/Week_03/Demo_03_State_Consistency` to explain why queue repair returns a new queue in the original valid-ID order and why a saved category snapshot does not change with the live registry.
- Check these predictions against your own code and tests, and explain the results in your existing work notes. Treat the demos as examples to reason from, not code to copy. When describing Copilot help, say which contribution you reviewed and how you verified it.
- Your local contribution note says only “coding in stuff for monday,” while the paired-project README describes work with Mark across the Monday, Tuesday, and Thursday stages. Your submitted code includes those stages, but code presence alone does not establish individual effort. Replace the placeholder with the functions and tests you personally contributed to or verified, and clarify any differences between your account and the paired-project record. The reviewed AL03 versions have the same required behavior; focus this clarification on accurate contribution notes and your understanding, not cosmetic code differences.