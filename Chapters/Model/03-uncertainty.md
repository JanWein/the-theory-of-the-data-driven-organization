# Uncertainty, Constraints, and Optimization {#ch-uncertainty}

The 2,400 positive cases in a year of 10,000 Ufer Mutual notices all have positive expected value in the benchmark. A shortage of trained callers couples decisions that could previously be made one at a time. Let $p_i$ be the posterior on the evidence available for case $i$ and $v_i=Vp_i-c$ its conditional incremental payoff. If each call consumes one slot, $a_i\in\{0,1\}$, and the limit is $B$ calls, choose

$$
\max_{a_i\in\mathcal A_\Gamma(s_i)}\sum_i a_i v_i
\quad \text{subject to}\quad \sum_i a_i\le B.
$$

Measured prior to selection, the total objective is the cohort counterpart of $NG$. Here the data acquisition costs already incurred are common across allocations.

## A value for the last slot

When cases have the same unit resource requirement and can be treated independently, a feasible positive value omitted while a smaller value is selected can be exchanged for it. Repeating this argument gives the optimal positive order. A value $m$ between the best rejected and the worst accepted case acts as a scarcity price. The individual threshold becomes $(c+m)/V$ where $m>0$. A case that is eligible may consequently wait despite having expected gain above zero.

Suppose verified evidence divides the 2,400 positives into 1,200 with $p_i=.80$ and 1,200 with $p_i=8/15$. Their mean is $2/3$, so the population experiment still matches [Chapter 1](#ch-information-value). Their values are $28$ and $44/3$ dollars. With $B=1{,}800$, gain before data costs is $1{,}200(28)+600(44/3)=42{,}400$. The next slot is worth $44/3$. Randomly allocating within all positives would earn $1{,}800(64/3)=38{,}400$. More precise evidence has value even if both scores already pass the unconstrained threshold. After $20{,}000$ of annual data cost, the selected policy earns $22{,}400$ against ordinary handling.

If case $i$ uses $h_i$ minutes, the fractional relaxation uses $a_i=1$ when $v_i>m h_i$ under an appropriate clearing price $m$. Calls can be indivisible. Ranking by value per minute then solves the relaxation and may fail for the actual feasible set. For capacity 12 minutes, choose among tasks of lengths 7, 4, 4, 4 with values 26, 14, 14, 13. The per-minute rule starts with 7 and adds a four-minute job to earn 40. The three four-minute jobs use all capacity and earn 41. Inspect the feasible alternatives when fixed staffing or required minimum access prevents fractional allocation. [@boyd2004]

## Uncertain capacity and severe outcomes

Before selecting a policy the organization may know only a scenario set. Write $W_j(\pi)$ for net value in scenario $j$ calculated with its eligible volume, decision effectiveness, costs and displaced work. Maximizing $\sum_j \omega_j W_j$ needs credible weights. Minimax regret minimizes $\max_j[\max_{\pi'}W_j(\pi')-W_j(\pi)]$ over the admissible choices. A service obligation can remove a policy before this comparison. For example, a mandate for limited waiting can require $\Pr_\pi(\text{delay}>H)\le\varepsilon$ for a named population. Expected dollar surplus is then evaluated within that limit. The event, period, and population define the constraint. Risk preference, thresholds, and bad outcomes have different roles.

## Exercises

**3.1.** In the annual allocation example let $B=1{,}000$. Compare optimal selection and random selection among positives. Give the next slot's value if the highest-priority group has no mandated quota.

**3.2.** At capacity 11 minutes, use the four indivisible jobs above. Compare the integer optimum with the fractional upper bound. Explain where the upper bound comes from.

**3.3.** Two permissible designs earn $(30,8)$ and $(22,16)$ thousand in routine and stress states, respectively. Compute the preferred choice at stress probability $.20$ and under minimax regret. Revisit if stress surplus must be at least 12.
