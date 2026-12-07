# Rules, Predictive Models, and MLOps {#ch-mlops}

Suppose a model estimates the probability of value from a timely call. Training, release, and actual operation use different cutoff and population decisions. Fixing the model's code gives no guarantee that $p$, $\ell_\theta(s)$, $q$, or the actual response to the output stay constant.

## Diagnosis before retraining

A pure covariate change alters the distribution of observable inputs with a stable conditional outcome given inputs. A pure label shift alters the outcome prevalence with a stable conditional distribution of inputs given outcomes. A change in the conditional outcome mechanism can invalidate a previously calibrated threshold. These descriptions concern different factorizations of a joint distribution, and inputs alone cannot reveal which invariance holds. Recheck effects at the level where the operating choice lives. [@sculley2015; @damour2022]

Suppose the benchmark $p=.20$ falls to $.10$ while $\alpha,\beta$ and costs stay fixed, and the original policy remains feasible. Then $g(+)=.08(38)-.09(12)=1.96$. Positive cases still have positive expected value, since their posterior $.08/.17$ exceeds $.24$. But $K/N=.80+1.20=2$ on the mature annual plan. With ordinary fallback, full coverage gives
$$
W/N = q\,g(+)-K/N = 1(1.96)-2=-.04.
$$
A stable ranking and high service availability do not justify continuation at this mix and cost. If eligibility or actions change underlying outcomes, compare causal and observed prevalence under the relevant policies separately.

## Selective outcomes and operating evidence

A case reviewed after a high score can supply better follow-up than a case left on ordinary handling. If 1,000 flagged decisions have known outcomes on only 500 and 200 of those pass an independent post-review criterion, the overall pass fraction lies in $[.20,.70]$ without further assumptions. The observed $.40$ is conditional on the reviewed observations. If lower-scoring cases get almost no verification, their true usefulness may be poorly measured. Keep a lawful evaluation arm with adequate follow-up, and record selection and thresholds. Reusing decisions to define training labels can reinforce the prior policy. [@lakkaraju2017; @perdomo2020]

Carry feature availability, approved dataset and role, model version, decision threshold, fallback, observed completions and the new cause of drift into the service registry. Compare offline features with actual serving values on the same permitted entity and cutoff. A shadow run can estimate output disagreements. A canary with appropriate assignment and controls measures changed actual service. If a necessary input is absent, mark it as absent or route to ordinary review under the tested policy. Restore the last acceptable role and record impact before incorporating a different route.

## Exercises

**36.1.** At benchmark signal accuracy, for which $p$ does the positive-only route first break even at $q=1,K/N=2$? Verify that the assumed policy is consistent locally.

**36.2.** Out of 1,200 treated-case records, 700 have mature outcomes and 210 pass the relevant quality check. Bound overall pass rate and say when a tighter claim might be justified.

**36.3.** A frozen score is unchanged but a scheduler lowers the review threshold. Specify what a controlled shadow comparison can show and what measured intervention is needed to estimate $W$.
