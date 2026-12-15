# Cost per finished task: 8¢ isn’t 10¢

An AI workflow can cost 8¢ each time it runs and still cost 10¢ each time it finishes the job. The difference is what you count.

## A synthetic example

Ten attempts cost $0.08 each, for a total of $0.80. Eight outcomes meet the completion criteria; the other two do not.

| Metric | Calculation | Result |
| --- | --- | --- |
| Cost per attempt | $0.80 ÷ 10 attempts | $0.08 |
| Cost per verified outcome | $0.80 ÷ 8 outcomes | $0.10 |

Define completion before you run the test. For a record update, that might mean the expected value is present on the intended record, not just that the agent reported success. Count each verified outcome once, and include the cost of unsuccessful attempts and retries in the total.

Track both numbers. Cost per attempt tells you what a run costs. Cost per verified outcome tells you what the work costs.

For more on measuring agent costs, see the [ALIS cost-per-task guide](https://helloalis.com/blog/cost-per-task-the-real-unit-economics-of-ai-agents).
