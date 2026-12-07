# Data Integration and Engineering {#ch-integration}

A batch policy waits for a common cutoff. An incremental policy can make the observation available as soon as its current version passes the relevant checks. Both routes use the contact decision. Delivery time changes which cases receive useful evidence and the value of contact when it arrives.

## A cutoff has an option cost

Let $q(t)$ be the fraction of cases with qualified evidence by time $t$. Hold the likelihoods among qualified evidence fixed and assume failures have ordinary fallback. A once-only publication at $t$ yields, in the region where calls are justified only on positives,
$$
G(t)=q(t)\big[p\alpha V_t-c\,\Pr(S=+)\big].
$$
When the positive contribution crosses zero, use the appropriate feasible optimum. A source may be more complete later while the call is less useful. A real time-to-action model values both margins.

Suppose qualified fractions at 5, 10 and 20 minutes are $.72,.90,.96$, with $V_t=50,44,34$, respectively. Under the reference likelihoods the positive contributions at those dates are $5.12,4.16,2.56$. One common release gives $3.6864,3.744,2.4576$ per eligible notice. Ten minutes is the best of these three before different release costs. If incremental delivery can use qualified first arrivals in each time band, independently of prior action, the value is
$$
.72(5.12)+(.90-.72)(4.16)+(.96-.90)(2.56)=4.5888 .
$$
Each case enters once at the first qualifying time. The improvement over ten-minute batch service is $.8448$ per case. At $N=10,000$ it can fund up to $8,448$ of incremental safe operation. With $6,000$ of added costs, the option is worth $2,448$. Timing can also change classification. In that case compute conditional value by band rather than assume the benchmark likelihoods.

![Expected gross value under three common cutoffs and delivery as qualified evidence first arrives.](Figures/33-model-releases.png){width=93% #fig-release-value}

## Release semantics preserve the mathematics

A transactional outbox can join a source write to its intent to publish. A log or change feed can carry committed inserts and corrections, with snapshot and change order explicitly related. Retries reuse an identity. A late observation can be a new valid fact rather than a repeat request to perform an old action. Event time describes when the fact occurred, processing or record time describes when it could be used, and a watermark states a model of completeness. A trigger decides when to publish. It is the contract to consumers and effect authority that decide whether a revision carries a new observable choice. [@akidau2015; @akidau2018; @bellemare2023; @odf2026]

A successful empty extraction and a failed refresh have different implications for the denominator and authority of a decision. A durable publisher records observation identity, effective scope, status and used source. Test a half-open window at its boundary, correction and replay, and exclusion of a second effect under the same intent. A decided case may retain original evidence even if the derived aggregate is corrected. [@odf2026; @jonescontracts2023]

## Exercises

**25.1.** At ten minutes, for the once-only route to match the five-minute result, find the minimum $q(10)$ at $V_{10}=44$ with the other inputs unchanged.

**25.2.** Suppose incremental delivery needs $10,000$ of additional annual cost and the evidence and decision comparison remain fixed. Find minimum scale for it to break even against the ten-minute batch.

**25.3.** A correction concerning a case in the first time band reaches the processor after a call. Define an observation event and effect identity that let a reviewer distinguish updated evidence from a duplicated action.
