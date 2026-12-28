# Spinwright

**University Project - Statistical Auditing**

Spinwright is an educational research project for statistical auditing of simulated slot machines.
This program proposes a controlled environment and experiment with a reference simulator[^3] and a deliberately biased[^1] variant. 
The project investigates whether statistical tests can
detect deviations from declared machine probabilities
and identify anomalies in simulated outcomes.

The planned architecture uses C for simulation and
Python for statistical analysis.

The initial Python prototype is implemented.
The graphical interface and C engine are under development.

## Design Preview

### Casino Floor

![Casino Floor](docs/design/v5/floor1.png)

### Research Lab

![Research Lab](docs/design/v5/statistics1.png)

[Full design preview](docs/design/v5/)

## Example Experiment

Suppose a single reel contains three possible symbols:
A, B, and C, with declared probabilities of 50%, 30%,
and 20%, respectively.

A hypothetical run of 1,000 independent spins might
produce the following results.

| Symbol | Expected count | Example count | Contribution to χ² |
| :---: | ---: | ---: | ---: |
| A | 500 | 540 | 3.20 |
| B | 300 | 270 | 3.00 |
| C | 200 | 190 | 0.50 |
| **Total** | **1,000** | **1,000** | **6.70** |

> [!NOTE]
> These results are illustrative and do not represent
> data collected from an implemented simulator.

### Expected Count

The expected count represents the number of times
a symbol is expected to appear based on its
declared probability.

The expected count is calculated using the formula:

$$
E_i = N \cdot p_i
$$

Where:

- $E_i$: expected count of symbol i.
- $N$: total number of spins.
- $p_i$: declared probability of symbol i.

For our example:

$$
E_A = 1000 \cdot 0.5 = 500
$$

$$
E_B = 1000 \cdot 0.3 = 300
$$

$$
E_C = 1000 \cdot 0.2 = 200
$$

### Observed Count

The observed count represents the actual number
of times a symbol appears during an experiment.

In our hypothetical example, symbol A appears
540 times instead of the expected 500 times.

Its observed relative frequency is therefore:

$$
\frac{540}{1000} \cdot 100 = 54\%
$$

However, this difference alone does not prove
that the simulator is biased.

### Chi-Square Goodness-of-Fit Test

The chi-square test is used to evaluate whether
the observed frequencies are consistent with
the declared probability distribution.

The formula is:

$$
\chi^2 = \sum_{i=1}^{k}
\frac{(O_i-E_i)^2}{E_i}
$$

Where:

- $O_i$: observed count.
- $E_i$: expected count.
- $k$: number of possible symbols.

#### Calculations

For symbol A:

$$
\frac{(540-500)^2}{500}=3.2
$$

For symbol B:

$$
\frac{(270-300)^2}{300}=3.0
$$

For symbol C:

$$
\frac{(190-200)^2}{200}=0.5
$$

The final chi-square statistic is:

$$
\boxed{\chi^2=3.2+3.0+0.5=6.7}
$$

### Interpretation

Since there are three possible symbols and
the probabilities are specified in advance,
the number of degrees of freedom is:

$$
df = k-1 = 3-1 = 2
$$

With a chi-square statistic of 6.7 and two
degrees of freedom, the approximate p-value
is 0.035.

At a predefined significance level of 5%,
this result would be flagged for further review.

However, statistical significance does not
necessarily indicate intentional manipulation.
A reference simulator can also produce
a flagged result due to random variation.



Each contribution is the squared difference between the observed and expected count, divided by the expected count.
With fixed probabilities and two degrees of freedom, the example gives a p-value of about 0.035.
At a preselected 5% significance level, this run would be detected for the review. An unbiased simulator can also produce a flagged run.



## How it works
 
```mermaid
flowchart TD
    A[Player spins the slot] --> B{Rig switch on?}
    B -->|No| C[Fair random numbers]
    B -->|Yes| D[Secretly biased numbers]
    C --> E[Spin results]
    D --> E[Spin results]
    E --> F[Auditor]
    F --> G[Randomness check]
    F --> H[Frequency check]
    F --> I[Sealed-result check]
    G --> J{Verdict}
    H --> J
    I --> J
    J -->|passes| K[FAIR]
    J -->|fails| L[RIGGED]
```

## Proposed architecture

```mermaid
flowchart LR
    A[Declared probabilities] --> B[Simulator]
    C[Optional bias] --> B
    B --> D[Recorded outcomes]
    A --> E[Expected counts]
    D --> F[Observed counts]
    E --> G[Chi-square test]
    F --> G
    D --> H[Entropy summary]
    G --> I[Audit report]
    H --> I
    B --> J[Commitment before reveal]
    J --> K[Verify revealed outcome]
    D --> K
    K --> I
```





 

## Documentation

- [Simulation Principles](docs/simulation.md)
- [Design v4](docs/design/v4/)
- [Design v5](docs/design/v5/)
- [Releases](https://github.com/LevXddd/spinwright/releases)

[^1]: A biased simulator is a simulator that uses
intentionally modified probabilities.

[^2]: A run of 1000 independent spins might produce the following illustrative counts.
Each contribution is the squared difference between the observed and expected count, divided by the expected count.

[^3]: a simulator that follows the declared probability distribution.

## Statistical Analysis

The simulator includes:

- Weighted random symbol generation.
- Reproducible simulations using seeded RNG.
- Observed and expected frequency calculations.
- Chi-square goodness-of-fit testing.
- Bias detection using a significance threshold.
- Repeated experiments to measure detection frequency.

P-values are calculated using SciPy based on the number of degrees of freedom.
