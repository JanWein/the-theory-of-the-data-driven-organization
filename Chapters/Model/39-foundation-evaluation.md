# Evaluating Foundation-Model Applications {#ch-foundation-evaluation}

Evaluate a candidate route on the same eligible decisions as a relevant comparator. In a synthetic exercise, verify the state and action consequences independently. In a field study, use valid causal evidence for effects such as avoiding work. The core comparison is the realized policy and its costs, with binding permissions and severe-error checks applied separately.

## Paired decision value

For a frozen case $i$ with known state, let $a_{Ai},a_{Bi}$ be the actions in the two simulated routes. The before-cost difference in result is
$$
d_i=(a_{Bi}-a_{Ai})(V\theta_i-c),\qquad
\widehat{\Delta G}=\frac1n\sum_i d_i.
$$
This formulation uses only decision disagreements. It weights an added useful call by $38$ and an added false call by $-12$ in the reference example. Model-only scores, claim support, and reviewer quality can help diagnose those disagreements. Each test still needs the proper denominator and current evidence. [@liang2022; @ribeiro2020; @kohavi2020]

In 200 paired authorized cases, B adds six true calls and 12 false calls. It removes two true calls and two false calls. Other actions coincide. Evidence is valid and scored independently. Sum differences are $6(38)-12(12)-2(38)+2(12)=32$, so $\widehat{\Delta G}=.16$. An extra cost of $.20$ per eligible case makes the point estimate of added net value negative. For independent representative cases the sample variance of $d_i$ is $(13,568-200(.16)^2)/199\simeq68.16$ and standard error about $.584$. An approximate interval for gross incremental value spans $\pm1.14$ around the point estimate. Per-case dependence, repeated use, or a purposely difficult sample requires a corresponding design. A synthetic worked result does not measure live inference. [@workshop2026; @nistgenai2024]

## Assure the evidence behind the score

Record tasks, admissible outputs, actual authority, expected sources and consequence of important errors. A collection of accepted answers can include spurious citations or unsupported claims. Score both the evidence chain and actual workflow behavior. For a judge that accepts eight of 40 independently judged unacceptable outputs, empirical false acceptance is 20% within that label. It cannot certify release by itself when the false accepts concern material commitments. Calibrate accepted and rejected outputs separately, check severity and subgroup scopes, and preserve protected trace information under role. [@mtbench2023; @huyen2025]

A controlled prompt trial changes one condition while fixing eligible case and evidence states. Challenge normal and adverse scenarios and test enforceable policy controls deterministically. Record latency, verification, repeated calls, actionable use and outcomes. Compare the staffing and expenditure actually feasible under the route rather than count every response as useful work.

## Exercises

**39.1.** In a paired sample of 300, B adds 12 correct calls and 10 false calls, and removes four correct calls and five false calls. Use the benchmark payoffs to find the point estimate of $\Delta G$. What is the largest added cost per eligible case that this estimate covers?

**39.2.** A judge rejects five of 100 acceptable outputs and passes six of 30 unacceptable outputs. Compute both errors and precision among its passes. State why performance in a different range of cases may change pass precision.

**39.3.** A product candidate changes parsing, prompts and provider at once. Design a release study that can isolate at least one mechanism and test an independent workflow limit.
