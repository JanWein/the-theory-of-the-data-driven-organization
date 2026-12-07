# Data, Measurement, and Meaning {#ch-measurement}

Case handlers observe a code on an intake record. The economic state is whether a call prevents avoidable work. A code can be measured correctly and still be a poor proxy for that state. The model now separates the latent event from the process that records it.

## What an observed rate measures

When $\alpha=\Pr(S=+\mid\theta=1)$ and $\beta=\Pr(S=+\mid\theta=0)$ are known and stable in the population, the positive rate $r$ satisfies
$$
r=p\alpha+(1-p)\beta,\qquad
p=\frac{r-\beta}{\alpha-\beta}\quad\text{if }\alpha\ne\beta.
$$
This identifies prevalence under the measurement model. If $\alpha=\beta$, the code is uninformative about $\theta$. When they are close, the inferred prevalence is sensitive to small errors in $r$. Inverting a report with outdated error rates can move an estimated prevalence beyond its feasible range. Sampling error, missing scope and misclassification each need a source of evidence. A reliability check for two readers can estimate agreement even when their shared definition misses the economic state. [@cohen1960; @jonespitfalls2019; @wangstrong1996]

Suppose a new supplier sends a positive rate of $.24$ in two regions. The first uses the benchmark $\alpha=.80,\beta=.10$, so $p=.20$. The second has the same sensitivity and $\beta=.20$, so $p=.04/.60=1/15$. Its positive posterior is $(1/15)(.80)/.24=2/9$, below $.24$. The regional two-state calculation now leaves even positives without a justified incremental call. Equal recorded positive rates are consistent with opposite service choices.

## A missed outcome is part of the denominator

Results are evaluated using observable evidence of repeat requests, with a follow-up window. If $y$ successes are observed for $n-m$ cases and $m$ outcomes are unknown, the population rate lies in
$$
[y/n,\ (y+m)/n].
$$
The endpoints assign all missing cases failure and success, respectively. If the measured event is undesirable, read the endpoints as best and worst event rates. A proposed follow-up that changes who can be measured cannot replace the original denominator in an effect estimate without further assumptions.

Suppose two groups of 1,000 have 220 and 180 observed repeat requests, with 30 and 70 missing outcomes. The first rate is in $[.22,.25]$ and the second in $[.18,.25]$. The possible reduction from first to second is $[-.03,.07]$. With outcome cost $L$ and action cost $c$, the incremental value for affected cases is bounded by the effect interval multiplied by $L$, less $c$, if the comparison is otherwise causally justified. With $L=200$, expected resource gain per additional treated case could be as low as $-18$ or as high as $2$. Selecting the visible cases alone can push the estimate across the action threshold. [@rubin1976; @hernanrobins2020]

Operational evidence can improve those bounds. Fix the unit, valid and observed dates, missingness status and scope. Sample both missing and received items under documented rights. A separate verified case audit supports the error process. Preserve an explicit missing outcome when the available evidence cannot determine a state.

## Exercises

**5.1.** A verified study gives $\alpha=.75$ and $\beta=.15$. An eligible region has positive rate $.30$. Compute $p$, its positive posterior, and $g(+)$ at benchmark $V,c$.

**5.2.** In two groups of 500, observed events are 120 and 95, with 10 and 25 missing. Give the possible reduction interval and per-case value interval for $L=300,c=12$ if this is otherwise an identified treatment comparison.

**5.3.** Two readers each mark 40 of 100 observations positive and agree on 76. Compute their chance-adjusted kappa under independence of their marginal draws. State a separate validation needed to use either coding as $\theta$.
