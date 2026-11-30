# AL09: Explainable Resource Ranking and Integrity

Name: [John Elijah B. Ferrer ]
Partner(s): [Aiden Cannon]
My contribution: [helped developed both monday's functions and thursday's functions ]

## Run

```powershell
py -3.14 main.py
py -3.14 test_assignment.py
```

The final app runs stage 3, taught Monday, November 30. This one README covers
the full assignment across Weeks 7-8.

## Work Notes

- Representation: [tags and profiles represent queues and stacks, while labels don't tell you anything]
- Scoring/ranking: [for LR003, it has the tags queues and collections, the profile queues and stacks. queues is weighted around 4 while the others are weighted 1. the matched weight is 4 and the combined-union weight is 6 which results in 4/6. if the weights are equal, LR002 and LR003 are tied but it's ID puts LR002 first. adding extra weight into the queues makes LR003 ahead of LR002.]
- Limits/integrity: [when removing LR013's tags, the ranking loses information about that resource's topics. changing the title only leaves recommendations alone because in the rankings, it only uses tags but changes the digest]
- Learning/debugging: [this assignment gave a good idea of how it can help with encrypting certain information and how it somewhat works for bitcoin in a sense]
- Collaboration: [since i was going to milwaukee to have my biometrics test, me and aiden decided to split the workload to have the time to finish this assignment and asking him to check if the code works on his end]

Keep these brief in your own words. Detailed evidence stays in your app and tests.

## Assistance

[AI had limited input with the process of this assignment, mainly just to fill in the gaps. it also helped me explain some of the concepts to get to understand what they are and what they do. ]

## Instructor Comments

[Reserved for instructor feedback.]