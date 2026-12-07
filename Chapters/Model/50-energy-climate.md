# Applications in Energy and Climate Adaptation {#ch-energy-climate}

A network can buy flexible capacity or reinforce local infrastructure. Severity has more than two states and effects cross institutional boundaries. Define net payoff of a policy in each scenario relative to ordinary operation. The same marginal choice applies with the full distribution and explicitly binding service constraints.

## Expected cost, regret and credible adverse states

Let $j$ index scenario with cost $C_{aj}$ for action $a$. When all stated costs include the necessary resources and there is no advance scenario signal, the common account evaluates plan $a$ relative to ordinary operation as
$$
W(a)=\sum_j \omega_j(C_{0j}-C_{aj}),\qquad \sum_j\omega_j=1 ,
$$
with weights describing the stated scope. A binding limit may require $C_{aj}\le\bar C$ in all credible scenarios, independent of weights. A comparison can instead minimize maximum regret relative to that scenario's feasible statewise reference best. This generalizes the economic models in [Chapter 3](#ch-uncertainty). [@ipcc2022; @boyd2004]

| Plan, in thousands | Modest | High | Extreme |
|---|---:|---:|---:|
| Ordinary arrangement | 80 | 210 | 450 |
| Flexible capacity | 130 | 180 | 310 |
| Reinforcement | 200 | 210 | 240 |

At weights $.60,.30,.10$, costs are 156, 163 and 207. With no other valuation or constraint, use the ordinary arrangement. A ceiling of 320 eliminates it and selects flexible capacity on expected cost. Scenario bests over the full candidate set are 80, 180 and 240. Worst regrets measured against those bests are 210, 70 and 120, respectively. If the scenario-best reference must satisfy the same all-scenario limit, compute those benchmarks over the reduced feasible set rather than mixing them. These calculations are not a forecast of extreme outcomes. Specify whose losses and operations the numbers include.

![The cost ceiling can remove an alternative whose expected cost is lower at the assumed scenario weights.](Figures/22-climate.png){width=93% #fig-scenario-choice}

## Physical measures and usable observations

If average generation in four quarter-hours is 90, 92, 83 and 87 MW, energy is $.25(90+92+83+87)=88$ MWh. Replacing the third reading by zero yields $67.25$ MWh. Where the decision time permits, obtain a valid reading or report an approved partial value with uncertainty. A geospatial decision similarly needs the correct footprint, coordinate system, and valid and observation dates. A flood extent measures hazard. Asset exposure, vulnerability and infrastructure dependencies affect the outcome of an actual intervention. Common formats and provenance can improve usability while changing which authorities have meaningful access. [@entsoe; @ogcstac; @ipcc2022]

## Exercises

**50.1.** Recalculate expected costs at weights $.45,.35,.20$ and impose a maximum scenario cost of 300. State the best option before and after the constraint.

**50.2.** Recompute the maximum regrets for the two feasible plans under the 320 ceiling when the scenario-best benchmarks are restricted to those two plans. Compare with the worst-regret choice under the full reference set.

**50.3.** A 15-minute observation of 110 MW is missing and a consumer reports zero. The other interval means are 100, 90 and 80 MW. Compute understatement if 110 is verified later. Give evidence roles for operational and historical uses.
