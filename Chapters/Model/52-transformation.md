# Transformation, Evaluation, and the Capstone {#ch-transformation}

The board must choose an operating design after the positive-signal study. The decision now depends on a revised case payoff, availability, information errors, honest domain effort and specialist capacity. This chapter solves a joint comparison using the notation developed so far.

## Calibrate the original signal at the pilot boundary

The study in [Chapter 6](#ch-causal-evidence) supports a modeled gross benefit of $24$ per positive case in its scope. The engineering benchmark assigned two thirds of positive cases to $\theta=1$. For this teaching extension assume that classification of types remains valid, intra-type payoffs are homogeneous, and adopt $V=36$, since $(2/3)(36)=24$. This is an explicit calibration assumption. The pilot alone identifies an average effect for tested positives and does not identify invariant effects for other score, route and user populations. The calculations below are conditional on follow-up evidence supporting those premises. All eligible ordinary service continues and $c=12,p=.20,N=10,000$.

## Compare three feasible designs before scarcity

Central service C retains the original likelihoods. Mesh service M employs governed domain products, avoiding some false positives and improving timeliness. An evaluated AI step A plus M detects additional cases of type one without increasing the modeled false-positive probability. The annual data, staffing of products and operating costs $K$ below include verification but exclude the $12$ per actual action already in $g(+)$. Assume all the parameters refer to the same eligibility, purposes and actual comparator. When evidence is unusable, use ordinary handling. No valuable negative-signal action is established in the specified regime.

| Design | $\alpha$ | $\beta$ | $q$ | Annual $K$ |
|---|---:|---:|---:|---:|
| C, central | .80 | .10 | .80 | 20,000 |
| M, domain products | .80 | .08 | .92 | 22,000 |
| A, M with evaluated AI | .90 | .08 | .92 | 25,500 |

For each design write $r_+=p\alpha+(1-p)\beta$, $g(+)=p\alpha(V-c)-(1-p)\beta c$, and compute $W=Nqg(+)-K$. C gives $r_+=.24,g(+)=2.88,W=3,040$. M gives $r_+=.224,g(+)=3.072,W=6,262.40$. A gives $r_+=.244,g(+)=3.552,W=7,178.40$. A leads M by $916$ in this calculation. Relative to C, assign the service improvement under M in an explicit order. First increase $q$ from $.80$ to $.92$ with the old signal, worth $3,456$. Then lower $\beta$ at new $q$, worth $1,766.40$. Owning the product adds $2,000$. The sum $3,222.40$ matches the total difference. Reversing the decomposition changes the separate increments because information and service interact. Count the joint gain once. [Chapter 13](#ch-strategy) derives the interaction.

## Add a real capacity constraint

Only 2,100 optional calls can actually be placed. Suppose using divisible planned volumes is appropriate and positives are exchangeable within a route with no improved way to prioritize. Expected available positives are 1,920 for C, 2,060.8 for M and 2,244.8 for A. C and M remain unchanged in this planning approximation. Under A use at most $B=2,100$ and $v_+=3.552/.244\simeq14.5574$ per call. The capacity-constrained A yields
$$
W_A(B)=2,100(3.552/.244)-25,500\simeq5,070.49 .
$$
M now leads. Additional worthwhile allocation from A would need the capacity or score needed to clear $W_M+25,500=31,762.40$ in gross action value. With constant payoff per used slot A matches M at about 2,182 slots. With slots fixed at 2,100, its selected cases need average net value of at least $31,762.40/2,100\simeq15.125$ per completed call if all other costs are unchanged. Extra capacity and better prioritization each have a price. At random arrival of cases in short periods or when scarcity is correlated with severity, evaluate actual realized policy instead of treating a minimum of expected quantities as an exact stochastic result.

![Value of each plan at different call capacities, with the original 2,100-slot plan marked.](Figures/34-model-capstone.png){width=93% #fig-capstone-capacity}

## Implement the economically preferred design

A relevant consumer must validate the reduction in false positives against actual case outcomes and effects, including scope and waiting. The platform supplies approved service and recovery, and a federation resolves conflicting definitions and authorization. Contracts allocate real staff effort and transfers, with independent verification where high effort is hidden. A reviewer needs authority to stop invalid routes, and drafts or advice cannot add completed contacts unless an execution path supports them. Before using these figures in a full continuation budget, confirm actual ability to support $B$, monthly variance, adverse outcomes, downstream service, and adherence to current constraints. [@hebborn2026guide; @sovereignos2026]

At a later decision time, compare operating alternatives on incremental prospective value and service. Historic spend can explain the original score but need not recur. Withdrawal costs, retained obligations and recovery must be verified before an approved switch. Record which successor would support the existing customers and the next measurable threshold to reopen the decision. [Chapter 51](#ch-migration) gives a separate explanation of learning during migration.

## Exercises

**52.1.** With the same revised payoffs and operating assumptions, suppose annual capacity is 2,200 instead of 2,100. Compute A's adjusted value and whether it now leads M. State the maximum incremental annual cost of the new 100 slots that this comparison can justify relative to staying at M.

**52.2.** Keep capacity at 2,100. At what annual $K_A$ does constrained A tie M, holding all benefits and other assumptions fixed? What additional evidence would let A improve the figure without reducing its fixed cost?

**52.3.** In M, part of the service improvement is sustained by hidden producer effort, costing $1,200$ beyond ordinary effort and included in $K_M$. An independently scoped test passes with probabilities $.30$ and $.70$. With zero incremental private benefit, find the minimum pass bonus and expected budget requirement, assuming a zero outside option and no negative fixed pay. Explain whether it should be added to the consolidated $K_M$.
