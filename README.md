# Spinwright

**University Project**

Spinwright is project that is proposed for CS50P stone. This program proposes a controlled environment and experiment with a reference simulator[^3] and a deliberately biased[^1] variant. At this moment, it is fair to mention that there is no runnable simulator or web application yet.

## Example experiment 

Suppose a single reel produces three symbols with declared probabilities, for example, of 50 %, 30 % and 20%. A run of 1000 independent spins might produce the following illustrative counts[^2].

| Symbol | Expected count | Example count | Contribution to χ² |
| --- | ---: | ---: | ---: |
| A | 500 | 540 | 3.20 |
| B | 300 | 270 | 3.00 |
| C | 200 | 190 | 0.50 |
| **Total** | **1,000** | **1,000** | **6.70** |

Each contribution is the squared difference between the observed and expected count, divided by the expected count.
With fixed probabilities and two degrees of freedom, the example gives a p-value of about 0.035.
At a preselected 5% significance level, this run would be detected for the review. An unbiased[^1] simulator can also produce a flagged run.


[^1]: A biased simulator is a simulator that uses
intentionally modified probabilities.

[^2]: A run of 1000 independent spins might produce the following illustrative counts.
Each contribution is the squared difference between the observed and expected count, divided by the expected count.

[^3]: a simulator that follows the declared probability distribution.
