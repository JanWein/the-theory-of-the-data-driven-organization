# Prediction, Intervention, and Causal Evidence {#ch-causal-evidence}

The benchmark takes $V\theta$ as given. In practice the potential benefit from a call is rarely observed for the same case under both actions. This chapter changes what is known about the payoff while retaining its incremental comparison.

## Potential outcomes and payoff

Let $Y(0),Y(1)$ indicate whether a repeat request would occur with ordinary handling or the early call. Assume processing one repeat request consumes $L$ in real resources. For an eligible evidence class $s$, set
$$
\tau(s)=\mathbb E[Y(0)-Y(1)\mid s],\qquad
v(s)=L\tau(s)-c .
$$
Here $L\tau(s)$ estimates $\mathbb E[V\theta\mid s]$ when the benchmark's effect structure fits. More generally, some cases may be harmed by the call, so the potential-outcome expression supports both directions and the best choice still compares $v(s)$ to zero. A predictive score for $Y(0)$ measures a different quantity from $\tau(s)$. Evidence of workload relief requires an intervention contrast within the evidence population. [@hernanrobins2020; @atheyimbens2017]

When cases are randomly assigned $Z$ within $s$, consistent treatment follows, and outcomes are fully observed with no spillover, $\tau(s)$ is identified by the difference in sample means as an estimate. With incomplete compliance, assignment identifies the effect of making the offer, the intention-to-treat effect. An organization can evaluate the offer as a policy by matching its outcomes and its actual cost. Under exclusion, monotonicity and a nonzero assignment effect on treatment, the outcome difference divided by the treatment-rate difference identifies a local effect among compliers, under the usual independence conditions. [@angristimbensrubin1996]

![Case complexity can influence both contact and rework. Randomized assignment can identify a policy effect under the stated conditions.](Figures/02-causal-evidence.png){width=93% #fig-contact-causal}

## The positive-signal pilot changes the account

Ufer Mutual randomizes 2,400 positive cases, 1,200 to each arm. Repeat requests occur in 40% of controls and 28% of the intervention arm. Under perfect compliance and the simple assumptions, the estimated reduction is $.12$. The estimated standard error is
$$
\sqrt{.40(.60)/1200+.28(.72)/1200}\simeq .0192.
$$
The approximate 95% interval is $.0824$ to $.1576$. If $L=200$, the point estimate of benefit before the call cost is $24$ per positive case. Expected net gain from calling a positive therefore falls to $12$ per positive when the earlier engineering estimate is replaced by this illustration. Retain the measured positive fraction $.24$. The variable gain per eligible notice becomes $.24(24-12)-.80=2.08$. A study of only positives supplies no causal support for treating negatives. To expand the policy, obtain appropriate evidence in the new eligible population.

If only 80% of assigned cases receive calls and no controls receive them, the observed effect of the offer remains $.12$ while the local effect under the additional assumptions is $.15$. Suppose the actual cost is $12$ only for completed calls. Expected cost per assigned positive is $9.60$, so the incremental resource gain for the offer is $24-9.60=14.40$. Charging $12$ also to every uncalled case would misstate the choice unless it represents a real reservation cost. The answer changes with the operational cost boundary.

## Exercises

**6.1.** A new randomized pilot on positives estimates $.35$ versus $.28$ repeat requests with perfect compliance. For $L=200,c=12$, compute gain per positive and gain per eligible at $.24$ positives and $k=.80$.

**6.2.** In the original pilot assigned and control call rates are $.80$ and $.10$. Find the local effect given the assumptions and the net gain of assignment if a call costs $12$ only when completed.

**6.3.** Calls in one arm use shared appointment slots and lengthen delays for controls. Identify the broken assumption and specify a design and cost measure that can distinguish displacement from gain.
