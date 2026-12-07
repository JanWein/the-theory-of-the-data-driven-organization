# Statistical Learning for Decisions {#ch-statistical-learning}

The posterior in [Chapter 1](#ch-information-value) is known in the initial calculation. A learning system estimates it from observations. The choice of loss and test population can now change the operating policy. The costs of data and review still enter $K$, and usefulness depends on reachable action under $\Gamma$.

## Regret from the wrong decision

Let $p_s$ be the true state probability conditional on the information the actor has, $v(s)=Vp_s-c$, and $a^*(s)=\mathbf 1\{v(s)>0\}$ where both actions are feasible. Let $\hat p_s$ substitute an estimate and let $\hat a(s)$ follow the threshold. In the unconstrained binary case,
$$
G(a^*)-G(\hat a)=\mathbb E[|v(S)|\mathbf 1\{a^*(S)\ne\hat a(S)\}].
$$
When decisions agree the difference is zero. When they disagree, the loss equals the gain of the better feasible action relative to the other. The identity reveals why score errors and action errors are not interchangeable. An estimate far off the posterior can cast no economic loss if it stays on the correct side. A small difference can change a marginal choice. For interactions and capacity, evaluate allocation across the cases rather than assume this separability. [@james2023; @guo2017]

Suppose four equal-sized evaluated classes have probabilities $.10,.20,.30,.55$. With $V=50,c=12$, conditional action values are $-7,-2,3,15.5$. The calibrated rule uses the last two, giving $G=18.5/4=4.625$. A strictly order-preserving transformation that doubles probabilities up to one gives $.20,.40,.60,1$. Used as though calibrated, it also calls the second class. Its value is $16.5/4=4.125$. Correcting the decision threshold for the transformation would restore the former policy. A benchmark in ranking or accuracy cannot alone show which threshold will be implemented.

## Determine what can be learned

A label for the receipt of a document can support a classification model. A label for whether action changed an outcome needs a credible design. If predicting an outcome distance, the population squared-error minimizer is the conditional mean. Alternative loss functions can target quantiles relevant to service lateness. A cluster or anomaly score can suggest cases to inspect without establishing a calibrated outcome probability. Use the simplest baseline that gives a meaningful comparison at the intended decision. Hold out people, sites or calendar periods matching future use, align features available by the serving cutoff, and evaluate subgroup and tail performance. [@james2023; @ameisen2020; @boehm2019]

For a finite held-out calibration set, split conformal intervals can deliver marginal coverage under exchangeability for the chosen score and procedure. Covering the full population at the nominal rate does not establish coverage by region or under a new data policy. Decisions with a service guarantee can require conditional evidence, a different withdrawal rule, or a separately accepted fallback. [@angelopoulosbates2023]

## Exercises

**35.1.** Keeping the four classes, let $c=18$. Find both policies' values and whether ranking agreement protects the threshold choice.

**35.2.** Under the original cost, only one of four equally large groups can receive calls. Assume order is correct and sizes and costs are equal. Compute policy value with the one-group limit and the opportunity cost of excluding the next group.

**35.3.** A fitted risk model is strong on a random split of historical rows, and accounts repeat. Design a stronger temporal and population comparison and name a source that would identify an action effect rather than a score.
