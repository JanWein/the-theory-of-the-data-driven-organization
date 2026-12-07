# Data Quality, DataOps, and Reliable Operation {#ch-dataops}

A release validates a new calculation before users depend on it. Quality checking has value if it changes which releases are accepted or lowers the cost of repair. Let the candidate be good with probability $1-p_D$ and defective with probability $p_D$. Compared with retaining the old product, a good release earns $B>0$ in expected net decision gain over its authorized scope, whereas a defective one loses $L_D>0$. Stopping gives zero incremental gain under the stated comparator.

## Value of a release gate

Let $\Pr(\text{pass}\mid\text{good})=\eta_G$ and $\Pr(\text{pass}\mid\text{defective})=\eta_D$. The passes-only gate gives expected value
$$
(1-p_D)\eta_G B-p_D\eta_D L_D-K_{\rm test}.
$$
If both outcomes can be used optimally, compare zero with the value contribution of each outcome, exactly as with $g(s)$ in [Chapter 1](#ch-information-value). The same rule requires the test and its costs to fit the deadline and independent assurance requirements.

Use $p_D=.10$, $B=8,000$, $L_D=40,000$. Immediate release earns $.90(8,000)-.10(40,000)=3,200$. A controlled check has $\eta_G=.95,\eta_D=.20$. The pass contribution is $6,840-800=6,040$. The fail contribution is $360-3,200=-2,840$. Optimal use of the check releases passes and holds failures. With $K_{\rm test}=1,200$, expected value is $4,840$, an improvement of $1,640$ over immediate release. Some quality gates have separate mandate. For example, incorrect unauthorized disclosure can require a stop even if paying for a test would appear expensive under a dollar model.

## Specify what each check establishes

A row-count and an independent total can both pass after a join assigns cases to the wrong entity. A schema test can miss a change in unit. A successful latest load says little about historical restore. Release evidence ties tests to intended use and the same code, policy and snapshot that will be made available. Reconcile record counts, freshness, known examples, cross-system grants and case-level consequences. If a valid success criterion counts incomplete or permission-invalid responses as failures, use that definition for the service budget. High-impact invalid authorizations need their own control and incident review. [@trewin2021; @southekal2020; @sre2016]

Consider 2,500 eligible requests and $q^\star=.992$. The allowed count of failures is $20$ at that boundary. Fourteen failed reads and nine distinct invalid grants consume 115% of that count. Correcting a reporting number does not restore service for affected consumers. Record active paths, consequences, who owns correction and acceptance, and the evidence of a candidate revision promoted under the rule.

## Exercises

**26.1.** Find the maximum affordable test cost in the release example. Give the posterior probability of defect conditional on pass.

**26.2.** Hold the good pass rate fixed and increase the defective pass rate to $.50$. With testing cost $1,200$, evaluate the best use of the two outcomes and its net value relative to direct release.

**26.3.** A pipeline passes aggregate totals after a compatible change but sends a user the wrong regional classification. Design and cost a better gate in terms of $\eta_G,\eta_D$ and $L_D$.
