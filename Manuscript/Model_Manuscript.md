# The Theory of the Data-Driven Organization

*How Data Creates Value Across Decisions, Domains, and Technical Layers*

## Preface {#preface .unnumbered}

A handler at Ufer Mutual can call a customer before a claim is sent for rework. The call costs time even when it prevents nothing. A better observation can support a different choice. The observation matters only if it reaches someone with the authority, capacity and incentive to act before the opportunity disappears.

These are the recurring objects of the book. A state makes an action more or less useful. A signal changes what can be learned. A decision right determines what can actually be done. Implementation, verification, and coordination use resources. Chapter 1 develops the smallest model connecting these objects. The rest of the book changes enough of its assumptions to ask what a new mechanism does. A data catalogue changes the chance of finding applicable evidence. A review changes the rate at which correct or mistaken proposals turn into actions. A decentralized architecture changes both signal use and operating costs. A supplier exit changes the set of feasible actions after disruption.

Jean Tirole's *The Theory of Corporate Finance* develops many institutional questions from an elementary contract and incentive setup, with relatively small changes as the question changes. Weinert's *The Theory of Insurance* builds from uncertain loss and consumption and then changes what can be shared, verified, contracted on or financed. Both books inform the method here. The substantive question comes from *How to Become a Data-Driven Organization*, whose six organizational capabilities have distinct roles in the same decision. ([Tirole 2006](#ref-tirole2006); [Weinert 2026](#ref-weinertinsurance2026); [Hebborn, Beier, and Weinert 2026](#ref-hebborn2026guide))

Parts I and II develop information, identification, timing, budget, control and incentives. Parts III through V connect those mechanisms to data management, shared services, Data Mesh, governance and sovereignty. Part VI makes the learned recommendation, verification, specialist work and actual effect distinct where AI is involved. Part VII changes the context and mandate across sectors. Part VIII combines the mechanisms in migration and a board-level decision at the original insurer. Most chapters introduce one dominant adaptation and show where it matters. The [Model Atlas](#app-model-atlas) is a chapter-level guide by mechanism.

Two different people can disagree about a project without disagreeing about the reported statistics. One may account for a transfer while the other measures whole-organization resources. One may assume a valid reserve of capacity and the other know it is missing. Each economic calculation states the comparator and the conditions it needs. Keep public duties and affected people's rights in the feasible set or an explicitly stated assessment. The algebra of incremental benefits does not determine the legitimacy of an action.

Ufer Mutual and the numerical examples are fictional. The accompanying Data Layer, OpenDataFabric, Sovereign Agentic OS and workshop inform the operational patterns, including scoped queries and release, historical observations, approvals and reconciliation of accepted effects. The offline lab uses fixed synthetic cases and local software. ([Data Layer Project 2026](#ref-datalayer2026); [OpenDataFabric Project 2026](#ref-odf2026); [Data-Masterclass 2026b](#ref-sovereignos2026), [2026a](#ref-workshop2026))

Read Chapter 1 before a specialized route. For organization and contracts, continue with Chapters 2, 9, 12, 13, 15, 28 and 30. For AI, use Chapters 35--42 alongside Chapters 4, 6, 9 and 12. Chapter 52 ties the paths together. All chapter exercises have worked solutions. The [notation and derivations](#app-model-tools) give a reference. The [review problems](#app-model-problems) combine the techniques into four additional decision studies.

## Part I · Information, Decisions, and Evidence

Begin with an action and a binary signal. Add time, imperfect measurement, causal identification, and investment.

### Decisions and the Value of Information {#ch-information-value}

A claim handler can make one early call. A call sometimes prevents a costly round of requests and sometimes consumes time without helping. Let $a=1$ denote the actual additional call and $a=0$ ordinary handling. Let $\theta=1$ indicate that the call has the modeled benefit. Write $p=\Pr(\theta=1)$, $V>0$ for the gross benefit in this state, and $0<c<V$ for the cost of the call. Incremental resources per case are

$$
u(a,\theta)=a(V\theta-c).
$$

Ufer Mutual starts with $p=.20$, $V=50$, and $c=12$. The expected value of calling without further evidence is $Vp-c=-2$. The best uninformed action is ordinary handling, giving $G_0=0$ in this comparison. An organization that already has a working check should use the value of its actual check as $G_0$.

#### An experiment and the best response

Let $S$ take values $+$ and $-$, with likelihoods $\ell_j(s)=\Pr(S=s\mid\theta=j)$. Write $\alpha=\ell_1(+)$ and $\beta=\ell_0(+)$. After receiving $s$, the posterior $p_s$ and threshold are

$$
p_s=\frac{p\ell_1(s)}{p\ell_1(s)+(1-p)\ell_0(s)},\qquad
a^*(s)=1 \ \text{if}\ p_s>c/V.
$$

Ties can go either way. The choice is best over feasible acts $\mathcal A_\Gamma(s)$ under the authority and operating arrangement $\Gamma$. In the initial model both acts are feasible at either observation, and the signal arrives before the opportunity disappears.

Define the unconditional contribution from taking the action when $s$ occurs: $$
g(s)=\Pr(S=s)(Vp_s-c)
    =p\ell_1(s)(V-c)-(1-p)\ell_0(s)c.
$$

A policy $\pi$ gives the probability of actual action at each observation. If outcomes are independent across opportunities and capacity is sufficient, maximizing each contribution independently gives $G^*=\sum_s[g(s)]^+$, where $[x]^+=\max(x,0)$. For any fixed rule $G(\pi)=\sum_s\pi(s)g(s)$. Given $N$ comparable opportunities and total incremental costs $K$ outside the action payoff, the net change is

$$
W=N[G(\pi)-G_0]-K.
$$

The formula keeps three comparisons visible. A posterior has to change a choice or its chance of delivery to create a gain. The feasible decision depends on rights, timing, and capacity. The resource gain must pay for obtaining and using the evidence. Later chapters vary these premises independently. ([Blackwell 1953](#ref-blackwell1953); [Howard 1966](#ref-howard1966))

#### The Ufer Mutual calculation

Use $\alpha=.80$ and $\beta=.10$. The positive event includes $.16$ of all cases from type one and $.08$ from type zero. Its probability is $.24$, the posterior is $2/3$, and the payoff contribution is $g(+)=.16(38)-.08(12)=5.12$. For a negative observation the posterior is $1/19$ and $g(-)=-7.12$. The optimal rule calls on positives and earns $G^*=5.12$ per eligible notice. At $k=.80$ per eligible notice its variable gain over the comparator is $4.32$. In a year of $N=10{,}000$ and $F=12{,}000$ in incremental fixed cost, $K=F+Nk$ and $W=31{,}200$.

Perfect type information earns $p(V-c)=7.60$ under the same payoff and feasible actions. This gives a gross upper bound on the improvement attributable to the decision. A report that always returns the same answer yields the uninformed policy, even if it is correct for most cases. If $\beta$ rises while $\alpha$ stays fixed, the marginal cost of extra false positives is $(1-p)c=9.60$ per unit of $\beta$ in the region where the rule calls only on positives. Beyond that region one has to solve the threshold again.

![The value of an early contact changes sign at a posterior of 0.24.](../Figures/01-information-value.png){#fig-contact-threshold width="93%"}

#### Usable evidence and fallback

Suppose evidence is usable with probability $q$, independent of type and of the produced result. When unavailable the system uses the same ordinary fallback as its comparator. In this case $G-G_0=q(G_{\rm good}-G_0)$, so an annual service breaks even at $q=(k+F/N)/(G_{\rm good}-G_0)$ when the denominator is positive. For the quoted benchmark the minimum is $.390625$. If cases of one type systematically go missing, absence can have a posterior of its own. Include it as a third outcome and apply the actual authority rule. Further inference never authorizes a call on an ineligible case.

The exercise comparing two observation designs uses an ordering behind this model. If $T$ can be generated by taking $S$ and running a state-independent random transformation conditional on $S$, someone with $S$ can reproduce any action rule based on $T$. At identical feasible actions, the best gross expected payoff under $S$ is therefore at least as large. Cost and eligibility enter the net comparison afterward. ([Blackwell 1953](#ref-blackwell1953))

#### Exercises · [Worked solutions](#solutions-01) {#exercises-01}

**1.1.** Keep $p,V,c$ and replace $\alpha,\beta$ by $.65,.15$. Compute both joint contributions, the positive posterior, and the highest evidence fee per eligible case before fixed costs.

**1.2.** Let the original experiment be usable with probabilities $.60$ for $\theta=1$ and $.80$ for $\theta=0$. Within each type usability is independent of the experiment draw. Find the posterior on absence and the policy and $G$ when action on absence is allowed. Compare when it is forbidden.

**1.3.** A downstream interface transmits the opposite label with independent probability $.10$. Find its $\alpha,\beta$, solve the action rule and explain the direction of the value difference.

### The Economics of Data and Its Institutions {#ch-data-economics}

The signal in [Chapter 1](#ch-information-value) can serve Claims Intake and a separate authorized planning team. Reusing the evidence may cost little at the source. It still requires a contract, quality support, and a credible right to use it. The producer may refuse a service that is valuable to other people.

#### Value, participation, and funding

Let $B_i=N_i(G_i-G_{0i})-K_i$ be the private operating value to consumer $i$ before its contribution. Assume benefits and local costs are for distinct uses, no capacity is shared yet, and each attainable outside option has increment zero. The producer spends a fixed $F$ to make the experiment available and pays $m_i$ for each admitted use. Let $T_i$ be the net transfer received by each participant. Set $T_i=-t_i$ for a consumer who pays fee $t_i$, and $T_D=\sum_i t_i$ for the producer. With risk-neutral participants and feasible balanced transfers, their participation conditions are

$$
t_i\le B_i,\qquad \sum_i t_i\ge F+\sum_i m_i .
$$

These inequalities have a solution with nonnegative fees and nonnegative $B_i$ exactly when $\sum_i(B_i-m_i)\ge F$. Necessity follows by summing the consumer limits. For sufficiency, choose contributions in $[0,B_i]$ totaling the required amount. If a consumer gets negative net benefit before payment, participation with a nonnegative fee is impossible. A subsidy or a different interface then requires separate agreement. ([Coase 1937](#ref-coase1937); [C. I. Jones and Tonetti 2020](#ref-jonestonetti2020))

The same arrangement can give a positive $W$ and fail the participation test under a constraint on who can pay. Fees reallocate value within the accounting boundary. Ongoing adapter work, support, and independent verification consume resources and belong in $K$. ([Goldfarb and Tucker 2019](#ref-goldfarbtucker2019); [Ostrom 1990](#ref-ostrom1990))

#### Worked comparison

The claims team can earn $B_1=20{,}000$ after its own staff and tool costs. Planning can earn $B_2=9{,}000$. The producer requires $F=23{,}000$ and $m_1=m_2=1{,}000$. A standalone contract with either team fails. Joint provision costs $25{,}000$, giving $4{,}000$ surplus. If the contract exactly covers cost, the first team can pay between $16{,}000$ and $20{,}000$: the lower bound is $25{,}000-B_2$ and the upper bound is $B_1$. With a $12{,}000$ purchasing cap for the first team, the total possible contribution falls to $21{,}000$. A central cost allocation or a smaller scope is necessary to implement joint provision under that constraint.

If either use consumes review slots needed by the other, enter the displaced resource before adding benefits. A shared producer can own the source definition while each use validates $G_i$ separately. A license or grant may bind one assignment and allow the other. Cross-organization sharing and open publication can impose costs on people outside the deal, so the sum of participant values can differ from social value. ([Hayek 1945](#ref-hayek1945); [European Union 2022a](#ref-eudga))

#### Exercises · [Worked solutions](#solutions-02) {#exercises-02}

**2.1.** Repeat the joint provision comparison with $B_2=6{,}000$. Give the first team's feasible interval under exact cost recovery. What is the effect of a $19,500$ purchasing cap?

**2.2.** A shared approval queue imposes $4,500$ of verified displaced work only when both consumers use the original service. Recompute the social surplus. Who could see a positive private gain even in this case?

**2.3.** The eligible consumers value use at 18, 12, and 5 thousand. Per-use costs are 4, 3, and 6 thousand and fixed cost is 20. Find the surplus-maximizing subset. Explain the participation or authority assumptions your result needs.

### Uncertainty, Constraints, and Optimization {#ch-uncertainty}

The 2,400 positive cases in a year of 10,000 Ufer Mutual notices all have positive expected value in the benchmark. A shortage of trained callers couples decisions that could previously be made one at a time. Let $p_i$ be the posterior on the evidence available for case $i$ and $v_i=Vp_i-c$ its conditional incremental payoff. If each call consumes one slot, $a_i\in\{0,1\}$, and the limit is $B$ calls, choose

$$
\max_{a_i\in\mathcal A_\Gamma(s_i)}\sum_i a_i v_i
\quad \text{subject to}\quad \sum_i a_i\le B.
$$

Measured prior to selection, the total objective is the cohort counterpart of $NG$. Here the data acquisition costs already incurred are common across allocations.

#### A value for the last slot

When cases have the same unit resource requirement and can be treated independently, a feasible positive value omitted while a smaller value is selected can be exchanged for it. Repeating this argument gives the optimal positive order. A value $m$ between the best rejected and the worst accepted case acts as a scarcity price. The individual threshold becomes $(c+m)/V$ where $m>0$. A case that is eligible may consequently wait despite having expected gain above zero.

Suppose verified evidence divides the 2,400 positives into 1,200 with $p_i=.80$ and 1,200 with $p_i=8/15$. Their mean is $2/3$, so the population experiment still matches [Chapter 1](#ch-information-value). Their values are $28$ and $44/3$ dollars. With $B=1{,}800$, gain before data costs is $1{,}200(28)+600(44/3)=42{,}400$. The next slot is worth $44/3$. Randomly allocating within all positives would earn $1{,}800(64/3)=38{,}400$. More precise evidence has value even if both scores already pass the unconstrained threshold. After $20{,}000$ of annual data cost, the selected policy earns $22{,}400$ against ordinary handling.

If case $i$ uses $h_i$ minutes, the fractional relaxation uses $a_i=1$ when $v_i>m h_i$ under an appropriate clearing price $m$. Calls can be indivisible. Ranking by value per minute then solves the relaxation and may fail for the actual feasible set. For capacity 12 minutes, choose among tasks of lengths 7, 4, 4, 4 with values 26, 14, 14, 13. The per-minute rule starts with 7 and adds a four-minute job to earn 40. The three four-minute jobs use all capacity and earn 41. Inspect the feasible alternatives when fixed staffing or required minimum access prevents fractional allocation. ([Boyd and Vandenberghe 2004](#ref-boyd2004))

#### Uncertain capacity and severe outcomes

Before selecting a policy the organization may know only a scenario set. Write $W_j(\pi)$ for net value in scenario $j$ calculated with its eligible volume, decision effectiveness, costs and displaced work. Maximizing $\sum_j \omega_j W_j$ needs credible weights. Minimax regret minimizes $\max_j[\max_{\pi'}W_j(\pi')-W_j(\pi)]$ over the admissible choices. A service obligation can remove a policy before this comparison. For example, a mandate for limited waiting can require $\Pr_\pi(\text{delay}>H)\le\varepsilon$ for a named population. Expected dollar surplus is then evaluated within that limit. The event, period, and population define the constraint. Risk preference, thresholds, and bad outcomes have different roles.

#### Exercises · [Worked solutions](#solutions-03) {#exercises-03}

**3.1.** In the annual allocation example let $B=1{,}000$. Compare optimal selection and random selection among positives. Give the next slot's value if the highest-priority group has no mandated quota.

**3.2.** At capacity 11 minutes, use the four indivisible jobs above. Compare the integer optimum with the fractional upper bound. Explain where the upper bound comes from.

**3.3.** Two permissible designs earn $(30,8)$ and $(22,16)$ thousand in routine and stress states, respectively. Compute the preferred choice at stress probability $.20$ and under minimax regret. Revisit if stress surplus must be at least 12.

### Learning and Decisions Through Time {#ch-sequential-learning}

At receipt, Ufer Mutual can act on its current evidence, wait for a better observation or continue ordinary handling. The value in [Chapter 1](#ch-information-value) compared outcomes available at the same time. Here the gross benefit of contact $V_t$ may fall with delay. Let $p_t$ be the current posterior and $q_t$ the chance that the anticipated next experiment will become usable, assumed conditionally independent of type and the outcome given present knowledge when it appears as a scalar multiplier.

#### The exercise option

For one remaining opportunity at time $t+1$, let $$
J_{t+1}(p')=\max_{a\in\mathcal A_\Gamma(s')}a(V_{t+1}p'-c).
$$ If waiting costs $k_{\rm wait}$, future value is discounted by $\delta$, and absence triggers the fallback with value zero, the value at $t$ is $$
J_t(p_t)=\max\left\{0,\ V_t p_t-c,\
 -k_{\rm wait}+\delta q_t\,\mathbb E[J_{t+1}(p_{t+1})\mid p_t,\text{usable}]\right\},
$$ where terms inconsistent with current authority are left out. This is backward induction. At the last time the option to wait disappears. With multiple cases a state must include available staff slots and pending work if they affect the next decision. Time and belief alone describe the displayed model because remaining actions and exercise cost have been specified.

Posterior odds after a result multiply by its likelihood ratio. After a second result the multiplier is its likelihood ratio *conditional on the first observation*. Treating reprocessed copies of the same photograph as independent observations would reuse the first evidence. A well-dated history preserves which source information is genuinely new. ([Wald 1945](#ref-wald1945); [Blackwell 1953](#ref-blackwell1953))

#### Worked delay and break-even point

At $t$ use $p=.20$, then $V_t=50$ and $c=12$. Calling without evidence gives $-2$. Tomorrow's result has the usual $\alpha=.80,\beta=.10$ but $V_{t+1}=36$, $q_t=1$, and $\delta=1$. The positive contribution is $.16(36)-.24(12)=2.88$. The negative outcome stays below threshold. With $k_{\rm wait}=1.10$, the value of waiting is $1.78$ per eligible case. It competes with the immediate purchased signal, if available, earning $5.12-.80=4.32$. If only waiting is available, a delayed experiment is worthwhile in this region when $V_{t+1}>[.24(12)+1.10]/.16=24.875$. More informative evidence can lose its value when the available action has diminished consequences.

In a sequence of service trials, time also changes what is statistically justified. A trial can decide in advance which tests to conduct, or use an inference design valid under its stopping rule. Opening a fixed-horizon significance test whenever a dashboard changes can alter the error rate. A stopping action for resource or safety reasons can be appropriate. Its implications for subsequent causal inference must follow the actual design. The opportunity to learn from bounded exploration is generally an organizational choice made alongside cost and eligibility, distinct from waiting for a single record. ([Johari et al. 2017](#ref-johari2017); [Dudík, Langford, and Li 2011](#ref-dudik2011))

#### Exercises · [Worked solutions](#solutions-04) {#exercises-04}

**4.1.** With the same future experiment and $V_{t+1}=28$, compute waiting value when $q_t=.80$, $\delta=1$, and the waiting fee is paid on every case. Compare it with ordinary handling.

**4.2.** Posterior after the first positive is $2/3$. A genuinely new test gives a likelihood ratio 2 conditional on that observation. Find the new posterior. Compute the posterior if the second item simply repeats the first with certainty.

**4.3.** The later signal is always perfectly informative. Compare a free result arriving at $V_{t+1}=30$ with the immediate $k=.80$ route. At what delayed $V_{t+1}>12$ would the free perfect result match it?

### Data, Measurement, and Meaning {#ch-measurement}

Case handlers observe a code on an intake record. The economic state is whether a call prevents avoidable work. A code can be measured correctly and still be a poor proxy for that state. The model now separates the latent event from the process that records it.

#### What an observed rate measures

When $\alpha=\Pr(S=+\mid\theta=1)$ and $\beta=\Pr(S=+\mid\theta=0)$ are known and stable in the population, the positive rate $r$ satisfies $$
r=p\alpha+(1-p)\beta,\qquad
p=\frac{r-\beta}{\alpha-\beta}\quad\text{if }\alpha\ne\beta.
$$ This identifies prevalence under the measurement model. If $\alpha=\beta$, the code is uninformative about $\theta$. When they are close, the inferred prevalence is sensitive to small errors in $r$. Inverting a report with outdated error rates can move an estimated prevalence beyond its feasible range. Sampling error, missing scope and misclassification each need a source of evidence. A reliability check for two readers can estimate agreement even when their shared definition misses the economic state. ([Cohen 1960](#ref-cohen1960); [B. Jones 2019](#ref-jonespitfalls2019); [Wang and Strong 1996](#ref-wangstrong1996))

Suppose a new supplier sends a positive rate of $.24$ in two regions. The first uses the benchmark $\alpha=.80,\beta=.10$, so $p=.20$. The second has the same sensitivity and $\beta=.20$, so $p=.04/.60=1/15$. Its positive posterior is $(1/15)(.80)/.24=2/9$, below $.24$. The regional two-state calculation now leaves even positives without a justified incremental call. Equal recorded positive rates are consistent with opposite service choices.

#### A missed outcome is part of the denominator

Results are evaluated using observable evidence of repeat requests, with a follow-up window. If $y$ successes are observed for $n-m$ cases and $m$ outcomes are unknown, the population rate lies in $$
[y/n,\ (y+m)/n].
$$ The endpoints assign all missing cases failure and success, respectively. If the measured event is undesirable, read the endpoints as best and worst event rates. A proposed follow-up that changes who can be measured cannot replace the original denominator in an effect estimate without further assumptions.

Suppose two groups of 1,000 have 220 and 180 observed repeat requests, with 30 and 70 missing outcomes. The first rate is in $[.22,.25]$ and the second in $[.18,.25]$. The possible reduction from first to second is $[-.03,.07]$. With outcome cost $L$ and action cost $c$, the incremental value for affected cases is bounded by the effect interval multiplied by $L$, less $c$, if the comparison is otherwise causally justified. With $L=200$, expected resource gain per additional treated case could be as low as $-18$ or as high as $2$. Selecting the visible cases alone can push the estimate across the action threshold. ([Rubin 1976](#ref-rubin1976); [Hernán and Robins 2020](#ref-hernanrobins2020))

Operational evidence can improve those bounds. Fix the unit, valid and observed dates, missingness status and scope. Sample both missing and received items under documented rights. A separate verified case audit supports the error process. Preserve an explicit missing outcome when the available evidence cannot determine a state.

#### Exercises · [Worked solutions](#solutions-05) {#exercises-05}

**5.1.** A verified study gives $\alpha=.75$ and $\beta=.15$. An eligible region has positive rate $.30$. Compute $p$, its positive posterior, and $g(+)$ at benchmark $V,c$.

**5.2.** In two groups of 500, observed events are 120 and 95, with 10 and 25 missing. Give the possible reduction interval and per-case value interval for $L=300,c=12$ if this is otherwise an identified treatment comparison.

**5.3.** Two readers each mark 40 of 100 observations positive and agree on 76. Compute their chance-adjusted kappa under independence of their marginal draws. State a separate validation needed to use either coding as $\theta$.

### Prediction, Intervention, and Causal Evidence {#ch-causal-evidence}

The benchmark takes $V\theta$ as given. In practice the potential benefit from a call is rarely observed for the same case under both actions. This chapter changes what is known about the payoff while retaining its incremental comparison.

#### Potential outcomes and payoff

Let $Y(0),Y(1)$ indicate whether a repeat request would occur with ordinary handling or the early call. Assume processing one repeat request consumes $L$ in real resources. For an eligible evidence class $s$, set $$
\tau(s)=\mathbb E[Y(0)-Y(1)\mid s],\qquad
v(s)=L\tau(s)-c .
$$ Here $L\tau(s)$ estimates $\mathbb E[V\theta\mid s]$ when the benchmark's effect structure fits. More generally, some cases may be harmed by the call, so the potential-outcome expression supports both directions and the best choice still compares $v(s)$ to zero. A predictive score for $Y(0)$ measures a different quantity from $\tau(s)$. Evidence of workload relief requires an intervention contrast within the evidence population. ([Hernán and Robins 2020](#ref-hernanrobins2020); [Athey and Imbens 2017](#ref-atheyimbens2017))

When cases are randomly assigned $Z$ within $s$, consistent treatment follows, and outcomes are fully observed with no spillover, $\tau(s)$ is identified by the difference in sample means as an estimate. With incomplete compliance, assignment identifies the effect of making the offer, the intention-to-treat effect. An organization can evaluate the offer as a policy by matching its outcomes and its actual cost. Under exclusion, monotonicity and a nonzero assignment effect on treatment, the outcome difference divided by the treatment-rate difference identifies a local effect among compliers, under the usual independence conditions. ([Angrist, Imbens, and Rubin 1996](#ref-angristimbensrubin1996))

![Case complexity can influence both contact and rework. Randomized assignment can identify a policy effect under the stated conditions.](../Figures/02-causal-evidence.png){#fig-contact-causal width="93%"}

#### The positive-signal pilot changes the account

Ufer Mutual randomizes 2,400 positive cases, 1,200 to each arm. Repeat requests occur in 40% of controls and 28% of the intervention arm. Under perfect compliance and the simple assumptions, the estimated reduction is $.12$. The estimated standard error is $$
\sqrt{.40(.60)/1200+.28(.72)/1200}\simeq .0192.
$$ The approximate 95% interval is $.0824$ to $.1576$. If $L=200$, the point estimate of benefit before the call cost is $24$ per positive case. Expected net gain from calling a positive therefore falls to $12$ per positive when the earlier engineering estimate is replaced by this illustration. Retain the measured positive fraction $.24$. The variable gain per eligible notice becomes $.24(24-12)-.80=2.08$. A study of only positives supplies no causal support for treating negatives. To expand the policy, obtain appropriate evidence in the new eligible population.

If only 80% of assigned cases receive calls and no controls receive them, the observed effect of the offer remains $.12$ while the local effect under the additional assumptions is $.15$. Suppose the actual cost is $12$ only for completed calls. Expected cost per assigned positive is $9.60$, so the incremental resource gain for the offer is $24-9.60=14.40$. Charging $12$ also to every uncalled case would misstate the choice unless it represents a real reservation cost. The answer changes with the operational cost boundary.

#### Exercises · [Worked solutions](#solutions-06) {#exercises-06}

**6.1.** A new randomized pilot on positives estimates $.35$ versus $.28$ repeat requests with perfect compliance. For $L=200,c=12$, compute gain per positive and gain per eligible at $.24$ positives and $k=.80$.

**6.2.** In the original pilot assigned and control call rates are $.80$ and $.10$. Find the local effect given the assumptions and the net gain of assignment if a call costs $12$ only when completed.

**6.3.** Calls in one arm use shared appointment slots and lengthen delays for controls. Identify the broken assumption and specify a design and cost measure that can distinguish displacement from gain.

### Causal Inference Across Settings {#ch-causal-transport}

A rollout region has more assisted notices than the region where the contact experiment ran. Even with the same economics of a repeat request, $G$ can change because evidence quality, treatment effect and case mix differ. Let $j$ index prespecified strata whose membership is available before the decision. Let $w_j$ be the target eligible-case share and $r_j=\Pr(S=+\mid j)$ under the proposed route. A policy supported only on positives has

$$
G_{\rm target}=\sum_j w_j r_j \,[L_j\tau_j(+)-c_j]^+
$$

under unrestricted positive-class action, stable stratum-specific causal effects and consistent costs and delivery. A group constraint or shared capacity changes the optimization. Multiply by $N$ and account for $K$ under target operation. ([Pearl 2009](#ref-pearl2009); [Hernán and Robins 2020](#ref-hernanrobins2020))

#### Worked transfer and an unsupported stratum

Assume positive rates are $.20$ in a web stratum and $.40$ in an assisted stratum. A controlled study gives $\tau_{\rm web}(+)=.06$ and $\tau_{\rm assisted}(+)=.14$, with $L=200,c=12$. The web conditional gain is zero and assisted gain is 16. The study mix of $.75/.25$ yields $G=.25(.40)(16)=1.60$. A target mix of $.30/.70$ yields $4.48$ per eligible notice under stable effects. Directly using the study result underprices the assisted-region service in this example. If the region adds a stratum with no evidence, report a bound or use the comparator on it. Extrapolation requires a new assumption. If the outcome definition or interpretation of the signal changes within an apparently shared stratum, weighting the rows cannot correct that problem.

Causal graphs help locate such failures. If channel affects both receipt visibility and completion, comparing actions conditional on that pre-action variable can help when it blocks confounding under the identification assumptions. Conditioning on a post-action verification step that both severity and the call affect can instead open a noncausal path. Publication time and membership before action are substantive design facts. ([Pearl 2009](#ref-pearl2009))

#### Other sources of variation

Suppose a pilot office's rate moves from $.34$ to $.24$ and a comparison office's rate from $.32$ to $.28$. Under a common trend for untreated outcomes, no anticipation, comparable composition and appropriate exposure, before-after differencing gives a causal reduction of $.06$. The pilot alone fell by $.10$. Policies that affect adoption dates can require cohort-specific estimation instead of a single pooled coefficient. A cutoff design estimates a local contrast at a threshold when potential outcomes vary smoothly and assignment is not manipulated there. Neither design by itself establishes target transport away from the studied populations and conditions. One can give $G$ a local population index until further evidence is available. ([Callaway and Sant'Anna 2021](#ref-callawaysantanna2021); [D. S. Lee and Lemieux 2010](#ref-lee2010))

#### Exercises · [Worked solutions](#solutions-07) {#exercises-07}

**7.1.** Change the target mix to $.60/.40$ web/assisted and hold the running two-stratum assumptions. Compute $G$ and $W$ at $N=10{,}000,F=12{,}000,k=.80$.

**7.2.** Twenty percent of a target is from a new stratum with $r=.40$ and a causal reduction bounded by $0$ and $.10$. The other 80% follow the previous target with $G=4.48$. Bound value before incremental program costs under the best stratum policy if that bound is all the information available about the new effect. What can be earned by using ordinary handling for the new stratum?

**7.3.** A new interpretation of "positive" is introduced at the pilot office at the same time as the treatment. Explain which causal or transport assumption it challenges and give one comparison to test the mechanism.

### Investment and the Attribution of Value {#ch-investment}

The $31,200$ annual value in [Chapter 1](#ch-information-value) assumes a mature year, usable evidence and an available alternative of ordinary handling. Investment pays before aggregate volume and evidence are known. Holding losses, action, and acquisition terms fixed, let capacity and support determine an effective $q_t$ in year $t$. If it is state-independent and unavailable cases take the comparator route, expected present value is

$$
\operatorname{NPV}=-I+\sum_{t=1}^T
\frac{N_t[q_t(G_{\rm good,t}-G_{0t})-k_t]-F_t}{(1+r_d)^t}.
$$

The formula assumes the evidence fee is charged on all eligible opportunities. Any documented charge only on successful delivery uses the corresponding $q_t$ factor in costs. The condition $G_{\rm good,t}>G_{0t}$ gives the partial effect of coverage on value. If reliability is improved in a low-volume period or a class with no useful action, its contribution is smaller. A promise that improves $q_t$ at more than the attainable extra gain has negative incremental value. ([Howard 1966](#ref-howard1966); [Brynjolfsson, Rock, and Syverson 2021](#ref-brynjolfssonjcurve2021))

#### Recompute the same project

Use $I=30{,}000$, $F_t=12{,}000$, $k_t=.80$, $N_t=(5{,}000,10{,}000,10{,}000)$, and $r_d=.08$. With $q_t=1,G_0=0$ and $G_{\rm good}=5.12$, annual flows are $9,600$, $31,200$, $31,200$. Present value is about $30,405$. Uniform $q$ instead gives a linear equation. Set $$
A=\sum_t N_t(1.08)^{-t},\qquad B=\sum_t(1.08)^{-t}.
$$ Then the coverage needed is $$
q^*=\frac{I+kA+FB}{5.12 A}\simeq .7191 ,
$$ under that original benefit calculation. At $q=.70$ the operational capability can be adequate in an ordinary year and still fail to cover transition investment at these volumes.

The pilot in [Chapter 6](#ch-causal-evidence) replaces $5.12$ by $.24(24-12)=2.88$. At full coverage the same startup project yields annual flows of $-1,600$, $8,800$, $8,800$, and initial NPV about $-16,951$. At the end of the first year the two $8,800$ flows would still be worth about $15,693$ relative to a zero future alternative. Actual migration and retirement costs belong in the future choice. This example keeps the measured outcome effect and the authorization and service assumptions separate.

![A revised estimate of the action benefit changes the investment account, including which costs recur.](../Figures/10-investment.png){#fig-investment-flows width="93%"}

#### A reversible experiment and a real resource account

Suppose expected full commitment value is $60,000$ in a favorable state of probability $.40$ and $-20,000$ otherwise. Immediate commitment is worth $12,000$. A perfect pilot that costs $8,000$ and preserves the favorable benefit produces $.40(60,000)-8,000=16,000$. If waiting removes $12,000$ of favorable value, the experimental route falls to $11,200$. The experiment pays only through improved action and scope. Work saved can serve extra claimants, leave staff available for other service, or release cash. Evaluate the actual next use and count the improvement once.

#### Exercises · [Worked solutions](#solutions-08) {#exercises-08}

**8.1.** In the three-year investment above let the same $q=.80$ apply each year and retain the original $G_{\rm good}=5.12$. Compute all flows and NPV.

**8.2.** At the end of year one use the pilot-revised flow and compare a validated form route paying $11,000$ annually over the remaining two years. Find its break-even immediate switch cost at $8\%$ with equivalent service.

**8.3.** A test costs $5,000$ and perfectly reveals a project's two possible values, $40,000$ at probability $.30$ and $-10,000$ otherwise. Compare immediate commitment, wait for the test without delay loss, and wait with a $9,000$ loss in the favorable branch.

## Part II · Vertical Coordination and Organizational Design

Let decision rights, time, metrics, and incentives change which value can be realized.

### Decision Rights from the Case Desk to the Board {#ch-decision-rights}

Head office controls the call budget. The handler sees the case-level evidence. Delegate the action, report the evidence to a central decision maker, or delegate subject to a review. All three are choices of $\Gamma$. Their feasible action sets and realized policies can differ.

#### A local objective and a central rule

The handler's decision value is $Vp_s-c+b$, where $b$ is a local advantage of recording one more completed call, in comparable units. It may reflect a performance measure or an effect on the handler's own work. If both actions are feasible, a rule implemented by the local choice satisfies $$
\pi_{\rm local}(s)=\mathbf 1\{p_s>(c-b)/V\},
\qquad G_{\rm local}=\sum_s \pi_{\rm local}(s)g(s).
$$ Setting the payoff facing this actor equal to the true incremental payoff would implement the common policy when information, allowed actions and resource constraints otherwise coincide. Where the central organization cannot observe real evidence or effort, direct instruction may fail to achieve that alignment. ([Galbraith 1974](#ref-galbraith1974); [Jensen and Meckling 1992](#ref-jensenmeckling1992))

In a benchmark with $b=0$, local use of positives earns $G=5.12$. A central queue sees the same timely authorized observation in 70% of cases and otherwise gives ordinary service. Its $G=.70(5.12)=3.584$. Delegation would earn an extra $1.536$ per case before monitoring and other costs. That advantage is fully due to the actual information available under each rule.

Now take $b=10$. The staff threshold falls to $.04$. The negative posterior $1/19$ clears it, so delegated staff call both classes. Then $G=Vp-c=-2$. The central route is preferable to this unmanaged delegation despite losing some timely evidence. Enforcing a sufficiently trustworthy rule costs money and may change $q$. Suppose a review mechanism retains $90\%$ of otherwise callable positives and prevents every negative call at a cost of $.70$ per eligible notice. Then effective $G$ is $4.608$ and value net of review is $3.908$. The gain compared with central review is $.324$ per case before differences in fixed costs. Both ability to verify negative evidence and the independent review's authority are needed for that conclusion.

#### Which right moves?

A rule that delegates who may call conditional on an authorized positive preserves a centrally set admissible set. A general right to call on all eligible notices changes the local feasible actions. Consent, equal access, and independent assurance can set limits on either regime. A record of reason and release time is useful when it establishes the relevant evidence and power to act. A delayed summary cannot substitute for a timely positive and a nominal veto cannot supply a review slot.

Incentives to collect and validate the observation are a second decision. If the same worker can affect what counts as a positive, pay for recorded activity can produce a further distortion in $\ell_\theta(s)$. [Chapter 12](#ch-people) treats that hidden action separately.

#### Exercises · [Worked solutions](#solutions-09) {#exercises-09}

**9.1.** With the original signal, find the smallest nonnegative $b$ at which a handler is just indifferent to calling on negatives. State the common value if all negatives are subsequently called.

**9.2.** Keeping the central route at $q=.70$, a delegated route enforces reviews and approves 85% of positives and no negatives at cost $x$ per eligible case. Find the greatest $x$ at which this route ties or beats central decision value.

**9.3.** A reviewer sees the schedule but cannot observe who read the document first. Show which authority or evidence choice would test the economic claim behind delegating the call.

### Processes, Queues, and the Design of Work {#ch-process-flow}

In [Chapter 4](#ch-sequential-learning), late evidence changed the value of contact. The same issue arises when a dataset is correct but its serving process waits. Let $H$ be the time from arrival to the last useful instant for an extra call. If all in-time cases receive equally effective evidence and late cases revert to ordinary service, $q=\Pr(T\le H)$ for end-to-end delay $T$. When the queue is independent of case type and signal result, this $q$ is the scalar in the benchmark.

#### Delays alter the experiment

Consider a stationary first-come, first-served queue with Poisson arrival rate $r$, independent exponential service rate $\mu>r$ and one server. In the M/M/1 model total time in system is exponential with rate $\mu-r$. Thus $$
q(H)=1-e^{-(\mu-r)H},\qquad \mathbb E[T]=1/(\mu-r).
$$ A derivation uses the geometric distribution of jobs seen by a Poisson arrival: conditional on seeing $n$ jobs, memorylessness gives a sum of $n+1$ exponential service times. Averaging the Laplace transforms of those sums over the geometric probabilities gives $(\mu-r)/(\mu-r+x)$ at argument $x$, the transform of the stated exponential. Under general stable conditions Little's law still gives average in-process inventory divided by matching exit rate as average flow time. It does not give the deadline probability without additional information about the delay distribution. ([Little 1961](#ref-little1961); [Massachusetts Institute of Technology 2004](#ref-queuecourse))

#### Value of faster handling

Let $r=8$ and $\mu=10$ per hour, $H=.5$ hours. Then $q=1-e^{-1}\simeq .6321$. Raising service to 12 under fixed arrivals gives $q'=1-e^{-2}\simeq.8647$. Keeping $G_{\rm good}=5.12$ and $G_0=0$, the extra value per eligible case is $(q'-q)5.12\simeq1.19$. For 10,000 notices it is about $11,906$. If the increment in $K$ for staffing is $10,000$, the modeled improvement is about $1,906$. A reduced average wait of one quarter-hour has a distinct value if people also gain from speed on cases whose decision did not change. Include that benefit only when separately estimated and outside the payoff already used.

Actual arrivals can surge together with service difficulty. Giving urgent cases priority may make $q$ depend on $\theta$ or $s$. Relief at intake can push more work to a second queue and reduce end-to-end coverage. Test product completion rather than one system's response. Reconcile starts, completed cases, timeouts, missing requests and abandonments in each boundary. An event log can help trace which tasks repeat or arrive late if its case association and observation window are known. Compare routine and peak periods before interpreting the gain. ([van der Aalst 2016](#ref-aalst2016); [Trist and Bamforth 1951](#ref-trist1951))

#### Exercises · [Worked solutions](#solutions-10) {#exercises-10}

**10.1.** With $r=8,\mu=10$, find $q$ for $H=.25$ hours. Compare $W$ with the half-hour benchmark at $N=10{,}000,k=.80,F=12{,}000$. Hold effectiveness of accepted calls fixed.

**10.2.** At $N=10{,}000$ and $H=.5$, how much can Ufer spend to increase $\mu$ from 12 to 14 in this model? Explain why the increment is smaller than from 10 to 12.

**10.3.** A queue dashboard divides all observed cases in progress by recorded completions. Some cases abandon without a completion event and the abandoned cases are predominantly urgent. Explain which parts of the theoretical comparison need repair.

### Metrics, Aggregation, and Reporting {#ch-metrics}

The board wants one indicator for repeat requests while team leads can distinguish web and postal-assisted notices. The share of cases in each channel changes. The same $N(G-G_0)$ comparison requires rates whose populations and weights fit the contemplated decision.

#### Separate what changed in each population

Let $r_{jt}$ denote an event rate for channel $j$ in period $t$, and $w_{jt}$ its eligible case share. The pooled rate $r_t$ is $\sum_jw_{jt}r_{jt}$. One exact decomposition is $$
r_1-r_0=\sum_jw_{j0}(r_{j1}-r_{j0})
        +\sum_j(w_{j1}-w_{j0})r_{j1}.
$$ Add and subtract $\sum_jw_{j0}r_{j1}$ to obtain the two terms. The first is a standardized rate movement at the old mix. The second is the composition change evaluated at new rates. Reversing the base yields another exact accounting convention. Publication should state the base, grain, valid times and eligible denominator. ([Kitagawa 1955](#ref-kitagawa1955); [B. Jones 2019](#ref-jonespitfalls2019))

In period zero Ufer reports web $.10$ and assisted $.40$ with shares $.90/.10$. The pooled rate is $.13$. In period one the rates are $.08,.30$ and shares $.20/.80$, giving $.256$. At the old mix the new rate is $.102$. Thus the standardized change is $-.028$ and the mix contribution is $.154$. A local manager who improved both rates can still face a higher aggregate load. A resource plan needs the new mix and exposure, whereas a comparison of like channels may use the old weights or another target.

![Both channel rates fall. The pooled rate rises because the case mix shifts toward assisted notices.](../Figures/04-metrics.png){#fig-mix-rates width="93%"}

#### A metric does not give the decision payoff

To give the measurement a resource interpretation, consider a properly identified effect within each channel. Suppose an authorized offer reduces rates by $.02$ and $.10$ among each channel's selected cases. A repeat request costs $L=200$. Against ordinary handling, the benefits conditional on offers are $4$ and $20$. At $c=12$, positive increments arise in the assisted channel. A universal route with old shares gives $G=.90(4-12)+.10(20-12)=-6.40$. A selective route gives $.10(8)=.80$. If the deployment mix becomes $.20/.80$, the selective route gives $6.40$ before acquisition and delivery costs. The treated effects here are assumed separately from the reported year-over-year differences. Replacing the causal evidence with the decomposition would impose an unverified assumption.

Measures can change the point at which staff record a request. A metric tree can tie activity to effect by recording eligible cases, timely opportunity, advice, completed action and later outcome. A denominator can follow existing cases, exits or exposure time. Stock counts at a date can be aggregated across disjoint rooms, whereas sums across dates have exposure units. Certification, meaning, and correction owner belong with the metric so changes can be traced through operating and reporting levels.

#### Exercises · [Worked solutions](#solutions-11) {#exercises-11}

**11.1.** At period one's rates, calculate the pooled rate for a $.50/.50$ mix and its change relative to period zero at the same mix.

**11.2.** Derive the minimum assisted share that makes a universal offer profitable before evidence costs using the illustrative causal effects. For a selective offer, find the share needed if $K/N=2$.

**11.3.** An assisted route closes more cases, so the latest monthly file omits fewer delayed cases than the earlier file. Describe a metric definition and cross-check for computing valid standardization.

### Incentives, Judgment, and Learning {#ch-people}

A producer can make evidence usable in more cases by resolving exceptions and checking interpretation. Effort $e\in\{0,1\}$ is chosen after funding and cannot be observed directly. An independent test $z\in\{0,1\}$ can be contracted on. Its pass probability is $\eta_e$, with $\eta_1>\eta_0$. Exerting high effort costs producer $i$ an additional $d_i$.

#### Incentives and a funding limit

Suppose the producer takes a fixed payment $t_i$ and a bonus $b_i$ on independent pass. Let $B_i(e)$ be the producer's direct local benefit and normalize common obligations. Then $$
U_i(e)=B_i(e)+t_i+\eta_e b_i-d_ie .
$$ High effort is implementable when $$
(\eta_1-\eta_0)b_i\ge d_i-[B_i(1)-B_i(0)],
\qquad U_i(1)\ge\bar U_i .
$$ The first follows by subtracting utilities. The second compares with the outside option. A negative required bonus can be replaced by zero if direct benefit already suffices and fixed pay meets participation. If the score can be manipulated more cheaply than real improvement, the stated two-effort choice set is incomplete. An externally checkable test must be responsive to the relevant work. ([Tirole 2006](#ref-tirole2006); [Holmström and Milgrom 1991](#ref-holmstrommilgrom1991); [Edmondson 1999](#ref-edmondson1999))

Let improvement raise state-independent evidence coverage from $.60$ to $.75$ for $N=10{,}000$, with benchmark $G_{\rm good}=5.12$. Its incremental operating resource value is $7,680$. Let $B_i(1)=B_i(0)=0$, $d_i=3,000$, $\eta_0=.30$, and $\eta_1=.70$. A risk-neutral producer with $\bar U_i=0$ and $t_i\ge0$ needs $b_i\ge7,500$, using tie-breaking in favor of high effort at equality. Expected bonus is $5,250$. Expected utility with $t_i=0$ is $2,250$. A budget cap of $5,000$ on expected transfer would block this implementation although, before verification expenses, social incremental surplus is $7,680-3,000=4,680$. Transfers affect who participates and what can be financed. At a consolidated boundary, count the real effort and verification work once.

![In the simplified incentive model, a greater difference in verifiable pass rates lowers the required bonus for high effort.](../Figures/32-model-incentives.png){#fig-effort-bonus width="93%"}

#### Better measures or stronger local rights

If signal fit is judged using a downstream test whose $\eta_0=.10$ and $\eta_1=.80$, the minimum bonus becomes $3,000/.70\simeq4,286$ and expected bonus about $3,429$. Paying for an independent test is attractive if it enables valuable effort after real test costs and budget requirements. A transfer saving to the buyer is not itself a consolidated gain. Another solution can give the producer an authorized share of actual benefits, raising $B_i(1)-B_i(0)$. A task with several outcomes can be harmed by rewarding one proxy while leaving maintenance, difficult reviews, or correction outside the measured objective. Exercise 12.3 examines the direction of that choice.

#### Exercises · [Worked solutions](#solutions-12) {#exercises-12}

**12.1.** Put $B_i(1)-B_i(0)=1,200$ into the original test. Find the minimum bonus and expected bonus. If $\bar U_i=2,000$ and $B_i(0)=0$, choose the nonnegative fixed payment needed for participation.

**12.2.** Hold $\eta_1=.70$, $d_i=3,000$, and no direct gain. If the cap on expected bonus is $4,200$, find the greatest allowable $\eta_0$ when the bonus alone induces effort.

**12.3.** A producer can improve source timeliness or change a timestamp so the dashboard is marked on time. State an alternative pass test, independent evidence of actual success and a cost to include in $K$.

### Data Strategy and Organizational Capabilities {#ch-strategy}

The six capabilities in *How to Become a Data-Driven Organization* can affect the same outcome. People determine the response to evidence. Quality affects its error rates. Architecture affects timely availability and cost. Governance defines allowed use and supports credible verification. Automation converts a decision into an actual result. AI can supply an experiment, lower search or review cost, or change the reliability of a recommendation. Treat these as changes to the common terms, and test which change is binding for a concrete decision. ([Hebborn, Beier, and Weinert 2026](#ref-hebborn2026guide); [Awati and Scriven 2023](#ref-awati2023); [Carruthers and Jackson 2021](#ref-cdo2021))

#### When two investments raise each other's return

Let $x,y\in\{0,1\}$ be an architecture improvement and an evidence improvement. Suppose $q_x$ increases with architecture, and gross value of the usable experiment $G_{\rm good}(y)$ increases with evidence quality. Keep eligibility, ordinary fallback $G_0=0$, action cost and capacity fixed. Let $K_{xy}$ record total annual incremental service costs on a common boundary. The surplus is $W_{xy}=Nq_x G_{\rm good}(y)-K_{xy}$. The difference in the return to doing $y$ with and without $x$ is $$
\begin{aligned}
W_{11}-W_{10}-W_{01}+W_{00}
&=N(q_1-q_0)[G_{\rm good}(1)-G_{\rm good}(0)]\\
&\quad -(K_{11}-K_{10}-K_{01}+K_{00}).
\end{aligned}
$$ A positive cross-difference means the investments are complements at the measured consequences. Shared staff shortages or required assurance can produce a positive cost cross-difference. Additional release rights may make no change in $G$ while a required data grant is absent. Treat multiplicativity as a stated operating assumption rather than a maturity score. ([Brynjolfsson, Rock, and Syverson 2021](#ref-brynjolfssonjcurve2021))

Set $N=10{,}000$, $q_0=.60,q_1=.80$, $G_{\rm good}(0)=5.12$ and $G_{\rm good}(1)=5.60$. Architecture costs $6,000$ more, evidence improvement $3,500$ more, and costs are additive. Relative to the existing operating arrangement, architecture alone adds $4,240$. Evidence alone adds $-620$. The pair adds $4,580$. The value of the evidence improvement conditional on upgraded architecture is $340$. The interaction is $960$, equal to $10{,}000(.20)(.48)$. A pilot can evaluate the interventions at the two values of the other capability or establish the mechanism with separately measured conditional performance.

A capability programme can also have serial constraints. If only $B$ calls can be handled, increasing $q$ may merely add unscheduled positive cases, so $qG_{\rm good}(y)$ ceases to describe realized gain. A responsible investment proposal states whose work is freed or replaced, whether authority moves, what other uses can share fixed spending, and which assumption would cancel the next commitment. Employee training or verified reallocation can increase actual response even with the same $q,\alpha,\beta$. Record its costs and observable effects.

![At benchmark cost and gross gain, a viable service needs about 39.1% qualifying coverage. The line applies to the specified basic fallback.](../Figures/31-model-coverage.png){#fig-coverage-cutoff width="93%"}

#### Exercises · [Worked solutions](#solutions-13) {#exercises-13}

**13.1.** Suppose combined operation requires an additional $1,200$ beyond the additive costs in the example. Compute the cross-difference and select the best option among the four.

**13.2.** A verified evidence improvement raises $G_{\rm good}$ by $.40$ and costs $3,500$ annually. Find the minimum state-independent $q$ for it to pay with $N=10{,}000$ and a fixed operating comparator.

**13.3.** A service manager promises that a catalogue and an assistant are complements. Specify a four-arm comparison, a plausible shared resource constraint and what has to be matched across arms.

### Portfolio Choice, Risk, and Independent Assurance {#ch-portfolio}

Two products share infrastructure and contribute separate decision gains. Ordinary monitoring estimates each product's risk of failure. The board may also have an obligation to retain adequate service during a common outage. Keep the limits on simultaneous failures in the choice of $\Gamma$.

#### Joint outcomes change portfolio choice

Let a common disruption occur with probability $\lambda_c$. Conditional on its absence, each of two routes fails independently with probabilities $f_1,f_2$. With $D_i$ the failure indicator, $$
\Pr(D_i=1)=\lambda_c+(1-\lambda_c)f_i,\quad
\Pr(D_1=D_2=1)=\lambda_c+(1-\lambda_c)f_1f_2.
$$ The second equality partitions the sample space by common cause. It equals the product of marginals only under particular circumstances. Expected additive lost value $\sum_i D_i B_i$ uses only each marginal, where $B_i$ is lost decision value if the route fails. A joint loss for having neither independent means of service uses the joint probability. Shared dependencies can also make nominal diversification ineffective.

Take $\lambda_c=.03,f_i=.05$. Marginal failure is $.0785$ and joint failure $.032425$. An alternative uses independent routes with the same marginals, producing joint failure $.00616225$. If joint failure triggers a real incremental disruption cost of $60,000$ beyond individual lost volume, reducing it is worth $(.032425-.00616225)(60,000)\simeq1,576$ per comparable period. If the independent route costs $1,200$ more, the added expected net gain is about $376$. If the organization's maximum joint risk is 1%, the common route is infeasible even when the dollar premium is greater. Independent tests should examine whether both routes rely on one metadata, grant, or runtime service. ([Institute of Internal Auditors 2024](#ref-iia2024); [National Institute of Standards and Technology 2010](#ref-nistcontingency2010))

#### The evidence for a board decision

An enterprise sees investments with overlapping users, registries and control paths. Sum real costs and measurable benefits at the correct organizational boundary, then evaluate portfolio constraints. A local success payment $T_i$ can implement action while remaining an internal transfer. A common control team uses finite time. Even with additive expected value, indivisible investments, correlated resource use, and limits on losses can couple decisions.

Worked comparison. Independent reviewer time can cover a new pilot costing $1,000$ to evaluate. The approval assumes independent failure. A targeted test reveals both designs depend on one exclusive access service, so risk now exceeds 1%. A narrowly scoped redundant identity path can become an alternative if it satisfies the entitlement and evidence requirements. Re-estimate its joint risk under matched disrupted conditions. Checking each route only in its normal case leaves the common-cause claim unidentified.

#### Exercises · [Worked solutions](#solutions-14) {#exercises-14}

**14.1.** Let $\lambda_c=.02,f_1=.04,f_2=.10$. Compute both marginal failure probabilities, true joint failure and the independent estimate using the marginals.

**14.2.** Under the original comparison, how high must the incremental joint loss be for independence to justify $2,000$ of added cost on expected value? Revisit when joint failure must not exceed 1%.

**14.3.** Two contractually independent providers use the same permission directory and model. Explain why the organization might rationally finance a standby evidence path even if the historical expected additive loss appears equal. Give one independence test.

## Part III · Horizontal Collaboration and Data Management

Let different owners invest, exchange evidence, and deliver an interpretation.

### Domains and Cross-Functional Work {#ch-domains}

Intake knows which document actually arrived. Claims owns whether the document is adequate evidence to call a customer. A shared product exposes a supported claim that another domain may use at a specified granularity and time. Scope the two authorities before assigning funding.

#### Ownership and the joint use decision

Suppose a shared mapping reduces the false-positive probability from $\beta_0$ to $\beta_1$. It preserves $\alpha,p,V,c$, publication deadlines and the positive-only rule. For one consumer the added value is $$
N[q\,g_1(+)-q\,g_0(+)]=Nq(1-p)c(\beta_0-\beta_1).
$$ The calculation holds actions fixed conditional on the observed positive label. If either experiment makes positives unprofitable, the optimizer changes and one must evaluate the positive parts. If the mapping affects multiple uses, sum distinct increments after adaptation and displaced work. A cross-domain measure needs an authority for operational meaning and a route to challenge incompatible versions. ([Evans 2003](#ref-evans2003); [Khononov 2021](#ref-khononov2021); [Skelton and Pais 2019](#ref-teamtopologies2019))

For Claims, use $N=10{,}000,q=1$ and reduce $\beta=.16$ to $.10$. Gross benefit is $5,760$. The consumer requires $1,000$ of local adoption effort, so $B_1=4,760$. Another authorized domain benefits by $B_2=3,500$ after its own adoption cost. Developing and owning the shared map costs $6,000$. Net value is $2,260$ if the two streams of benefit are real and distinct. At cost recovery, Claims' contribution can lie in $[2,500,4,760]$. Neither the producer's decision right nor the cost recovery alone requires both teams to implement a new consumer rule. A separate commit can provide the expected uptake. [Chapter 2](#ch-data-economics) gives the underlying participation result.

#### The boundary can be tested

A domain can own the definition of a source status, another a downstream check, and a federation a namespace or compatibility rule. The mapping reduces $\beta$ only if the existing definition really creates false positives for this use. A second consumer can require a different effective date, context, or qualifier. Sharing the meaning where it is genuinely common lowers cost. Publishing identical names across two meanings can increase false confidence.

Suppose two reporting domains independently build local projections for $3,400$ each and achieve the same consumer value. A shared version at $6,000$ plus $1,000$ of extra cross-domain interpretation costs more than two local versions under those assumptions. If the standard supplies another consumer $1,500$ of verified surplus after its own use and the same recurring support costs, the shared option leads by $1,300$. The organizational choice depends on actual reuse, compatibility effort and the marginal extension cost. The deployable agreement sets how a change is announced, validated and retired. ([Strengholt 2023](#ref-strengholt2023); [A. Jones 2023](#ref-jonescontracts2023))

#### Exercises · [Worked solutions](#solutions-15) {#exercises-15}

**15.1.** Repeat the Claims mapping calculation at $q=.75$, holding the per-consumer adaptation costs. Compute joint surplus and the interval for Claims' contribution.

**15.2.** At $Nq=8,000$ and $p=.20,c=12$, find the minimum reduction in $\beta$ needed to justify $3,840$ of incremental cost on gross decision value. State the two main constancy assumptions.

**15.3.** Give an acceptance test where two domains can both use a field called "received" under different definitions. Record how its result enters either an unconditional likelihood or cost comparison.

### Semantics, Identity, and Time {#ch-semantics}

Likelihoods in the common model refer to evidence about the case in hand. A product can calculate the correct signal for a different case and attach it to the current one. This changes the experiment actually presented to the decision maker.

#### A random mislink

With probability $1-\varepsilon$, Ufer links the right evidence. With probability $\varepsilon$, it links an independent record from the same population. Assume mislinking is independent of state and score. Let $r=p\alpha+(1-p)\beta=.24$ be the population fraction positive. The linked experiment has $$
\alpha'=(1-\varepsilon)\alpha+\varepsilon r,\quad
\beta'=(1-\varepsilon)\beta+\varepsilon r,
$$ so the positive contribution becomes $$
g'(+)= (1-\varepsilon)g(+)+\varepsilon r(Vp-c)
      =5.12-5.60\varepsilon .
$$ The overall flag rate stays $.24$. With $\varepsilon=.10$ the best policy still calls on positives and earns $4.56$, down $.56$ per eligible notice. Using the old posterior would overstate expected gains even though the count of flagged cases reconciles. If $\theta$ or the observation affects who gets linked, the mixture can have different conditional probabilities and the simple formula changes. Authorized validation needs hard cases, household or service clusters, and cases where nothing was linked. ([Fellegi and Sunter 1969](#ref-fellegisunter1969); [Strengholt 2023](#ref-strengholt2023))

In a probabilistic linkage design, prior odds of a true match in the candidate pool can be much smaller than one. A feature with likelihood ratio 18 changes prior odds $1:99$ to $18:99$, giving $18/117$. A high-quality lexical or embedding similarity becomes a candidate signal. The cost of merging the wrong entities and the rights tied to their records determine the appropriate threshold and review. About one in six candidates is a match under this example even after the evidence. Combining fields under conditional independence is justified only if their dependencies are handled. ([Fellegi and Sunter 1969](#ref-fellegisunter1969))

#### Which history can support the action?

A contract endorsement can take effect in May and become visible during a June correction. An authority reviewing a May decision uses the source release visible then. A restatement applies the endorsement to the proper historical valid time using current knowledge. The two questions can yield different evidence $s$ for the same $\theta$. Retain both valid and observation times, versions of identity mappings, and a product revision whose disclosed scope fits a particular decision. A test of prospective performance must join as known at its action time. ([Fowler 2021](#ref-fowler2021); [OpenDataFabric Project 2026](#ref-odf2026); [World Wide Web Consortium 2013](#ref-w3cprov))

#### Exercises · [Worked solutions](#solutions-16) {#exercises-16}

**16.1.** In the random mislink model compute $\alpha',\beta'$ and annual $W$ at $\varepsilon=.20,N=10{,}000,K=20{,}000$. Take ordinary handling as comparator.

**16.2.** With total data cost of $2.56$ per eligible case, find the largest $\varepsilon$ for which investing remains break-even or better under random replacement and the original action economics.

**16.3.** Current tables contain a verified update coded effective before last month's decision date. Explain how to construct separate estimates for the action actually available and a decision recalculated under timely corrected information.

### Metadata, Catalogs, and Interoperability {#ch-metadata}

A product can be valid and remain economically invisible. To use the intended evidence, a consumer must find it, obtain an authorized route and select an applicable version. Let $D$ indicate discovery, $A$ successful lawful access and $M$ semantically correct selection by the deadline. The chain rule gives

$$
q=\Pr(D)\Pr(A\mid D)\Pr(M\mid D,A).
$$

No independence among the three events is required. Multiplying $q$ by the usual gross value also assumes successful selection has the same state and signal distribution specified for the benchmark, and failures use ordinary handling. Unsupported use of the wrong product can instead alter $\ell_\theta(s)$ or induce an incorrect action. ([Olesen-Bagneux 2023](#ref-olesen2023); [World Wide Web Consortium 2024a](#ref-w3cdcat), [2013](#ref-w3cprov))

#### Value one margin at a time

At discovery rate $.60$, lawful access conditional on discovery $.80$, and correct timely use conditional on both $.90$, $q=.432$. A catalogue and terminology improvement increases discovery to $.80$ with later rates unchanged. Coverage becomes $.576$. On 10,000 benchmark notices, annual extra gross gain is $10,000(.144)(5.12)=7,372.80$. If data stewardship, indexing and support add $6,000$ of resource cost, net gain is $1,372.80$. A higher discovery rate has smaller value when access queues block most lawful users. At access rate $.40$, improving only discovery earns $3,686.40$ versus the same resource cost.

An enterprise catalogue records owners, versions, meanings, time scope, provenance, service status and a route to request use. Some metadata may require its own access rule. A test can distinguish finding a project by name from successfully obtaining the correct current answer under a particular role. DCAT can describe catalogue entries, a shared vocabulary can give accepted terms, and shape checks can specify mandatory attributes. Successful schema validation establishes structural conformance. The mapping between the validated entry and a true decision remains a separate empirical claim. ([World Wide Web Consortium 2024a](#ref-w3cdcat), [2009](#ref-w3cskos), [2017](#ref-w3cshacl2017))

#### An access experiment

Suppose a redesigned index finds many additional products for users with restricted roles. They can still lack authority for those particular products. Test at the authorized purpose and role, including discovery of a safe description and a prohibited request. Check which discoveries are new useful opportunities. Both error rates and a correct stop have economic consequences. If a reader confidently selects a stale rule, separate its payoff from an ordinary fallback before comparing $W$. Decommissioned entries can direct searches to a certified successor and preserve a dated description for historical review.

#### Exercises · [Worked solutions](#solutions-17) {#exercises-17}

**17.1.** Starting from the original three factors, raise authorized access from $.80$ to $.90$ without changing discovery or correct use. Find the maximum annual increment to $K$ under benchmark $N=10{,}000$ and $G_{\rm good}=5.12$.

**17.2.** Run the new discovery UI at $.80$. Authorized and qualified factors remain $.80$ and $.90$ in one population. In another the qualified factor falls to $.60$. If each population has equal volume and common gain, compare aggregate coverage with the original $.432$ and value the improvement annually.

**17.3.** A catalogue search study sends one query per known product name. Explain which probability its outcome can inform and design one useful extra test of deployable scope.

### Data Products, Contracts, and Service Objectives {#ch-data-products}

A data product commits to a service with known eligible requests, a scope, and a declared quality or reliability target. A product meant to support early calls can promise that usable evidence will be delivered before the call cutoff. Let $q$ be its delivered usable rate, with the qualifications of [Chapter 1](#ch-information-value), and let $G_{\rm good}=5.12$ for timely evidence.

#### Reliability has a price and a boundary

Two possible service levels offer $q_L=.70$ and $q_H=.90$. Holding usable signal quality and the fallback fixed, the case value of higher service has the annual effect $$
W_H-W_L=N(q_H-q_L)(G_{\rm good}-G_0)-(K_H-K_L).
$$ In 10,000 eligible cases, the increment in $NG$ is $10,000(.20)(5.12)=10,240$. If the higher tier requires $11,000$ more annual engineering and review effort, the net change is $-760$. If an operative service promise requires $q\ge.85$ and specifies the observed population, only the higher tier is eligible among these two. A $G$ estimated from a much broader service can misprice the gain in this specific class.

With a target $q^\star$, an error budget over $N$ eligible uses is $N(1-q^\star)$, assuming the relevant unit of failure is an eligible use. The target needs a clock, event and measurement boundary. In a period of 10,000 eligible cases at $.90$, acceptable ordinary misses number 1,000. A service can meet the count while systematically missing a protected class or exposing data. A legal or policy boundary constrains actions independently of budget. For a service made of sequential stages, $q=\Pr(Q_1)\Pr(Q_2\mid Q_1)\cdots$. Standalone supplier uptime is insufficient for the product chain. ([A. Jones 2023](#ref-jonescontracts2023); [Beyer et al. 2016](#ref-sre2016))

#### Commit to the right thing

A supplier may control version stability, production of meaning and response to incidents. A consumer chooses its own allowed fallback and validates compatibility. Data contracts can commit to schema, identity, freshness, revisions and a contact. Publish the difference between latest accepted, failed, withdrawn and still pending. Test whether a new version can be used on cases with rights changes and late responses. Charging a service credit reallocates money and may provide useful discipline if its verification is independent. A hard limitation on support capacity requires the task and budget for higher reliability. The incentive analysis in [Chapter 12](#ch-people) separates funding from the real effort spent.

Suppose two consumers rely on a mapping with different deadlines. The first can tolerate four hours and gains $NG$ from a scheduled batch. The second loses most of $V$ after 15 minutes. A product can provide a safe fast path and a certified historical path with distinct guarantees. Treat the second interface as an economic change at its actual deadline and include its cost. Publishing a weaker average service claim can enlarge the catalogue while preserving the original shortage.

#### Exercises · [Worked solutions](#solutions-18) {#exercises-18}

**18.1.** Contract L has annual cost $18,000$ at $.70$, and H $29,000$ at $.90$. Compute $W$ for each with common benchmark, and the extra volume at which their scores tie if all costs stay fixed.

**18.2.** Two serial steps deliver $98\%$ probability of completing the first and $95\%$ conditional completion of the second. Compute end-to-end usable coverage and number of misses at 20,000 eligible uses. Which target can an upstream supplier claim from this alone?

**18.3.** Define a contract test for a metric that must be certified by 10:00 and for a late correction at 10:10. What can be charged, trusted and revised?

### Business Intelligence, Interfaces, and Adoption {#ch-decision-interfaces}

A reliable product supplies $+$ and $-$ through a screen. Whether the user calls still depends on interpretation, workload and authority. Let $u=\Pr(a=1\mid S=+)$ and $v=\Pr(a=1\mid S=-)$ in a given interface, when the evidence is usable. Suppose action propensity within a displayed class is independent of underlying type. Then

$$
G=q[u\,g(+)+v\,g(-)]
\quad\text{with ordinary fallback.}
$$

The formula follows by conditioning on the displayed class and expanding expected payoff. If the screen gives further relevant information, break the class into smaller cells. The observed adoption rate $u\Pr(+)+v\Pr(-)$ does not identify decision value without the class and consequence information. ([DeLone and McLean 2003](#ref-delonemclean2003); [Amershi et al. 2019](#ref-amershi2019))

#### Worked comparison

The original interface gives $u=.60,v=.05$. The second gives $u=.80,v=.08$. With the Ufer likelihoods and common complete coverage, gross values are $.60(5.12)+.05(-7.12)=2.716$ and $.80(5.12)+.08(-7.12)=3.5264$. The new interface produces an extra $.8104$ per eligible case when usable. At annual $N=10,000,q=.90$ with state-independent coverage, the gain is $7,293.60$. At $7,000$ extra operating cost the net increase is $293.60$. Quality of interpretation has distinguishable losses. Increasing $u$ by one percentage point earns $.0512$ per usable opportunity, while increasing $v$ by one percentage point costs $.0712$. If the only verified design change were more attempts under both labels, one could derive a maximum affordable increase in $v$ rather than equating all use with adoption value.

A controlled field comparison tracks eligible exposure, comprehension, permitted action and outcomes. Appropriate access, visual hierarchy, accessible equivalent information, and views of uncertainty support valid interpretation. Check who can see and correct the evidence and what happens outside the normal display. A task study with healthy users and simple examples can miss late inputs, language, connectivity and workload in actual use. ([World Wide Web Consortium 2024b](#ref-w3cwcag22); [Kohavi, Tang, and Xu 2020](#ref-kohavi2020))

#### Exercises · [Worked solutions](#solutions-19) {#exercises-19}

**19.1.** Compare a design raising $u$ by $.15$ and $v$ by $.10$ at $q=1$. Compute the resulting gross increment irrespective of their starting levels, provided probabilities remain admissible.

**19.2.** With $q=.80,N=10,000$, a screen costs $5,000$ more per year and raises $u$ by $.20$. Find the largest increase in $v$ it can absorb on economic grounds.

**19.3.** The new interface has more clicks and a lower approved-call volume. Explain why this evidence is inconclusive and design a test so a service owner can estimate the terms in the value formula.

### Data Sharing Beyond the Organization {#ch-ecosystems}

A repair partner observes receipt status earlier than Ufer. Sharing the status can improve $q$ for lawful users at both organizations. The partner may have little direct reason to document accurate time and scope, and people outside the agreement may bear additional costs. This extends [Chapter 2](#ch-data-economics) to a transfer between institutions.

#### Private and social exchange conditions

Let $B_U=N(G-G_0)-K_U$ be Ufer's value after local incremental use cost. The provider incurs real cost $K_P$ and gains local benefit $B_P$ through its own service. The provider receives fee $t$, and a third party bears real expected cost $H_{\rm ext}$. Assume zero incremental outside choices, risk neutrality, a legally authorized purpose, and no other compensation. The fee can induce participation for both when $$
K_P-B_P\le t\le B_U .
$$ Social surplus is $B_U+B_P-K_P-H_{\rm ext}$, treating $t$ as a transfer. The signed parties can agree even if the external cost makes total value negative. A privacy or other rights restriction belongs in the feasible set regardless of measured dollars. ([Goldfarb and Tucker 2019](#ref-goldfarbtucker2019); [European Union 2022a](#ref-eudga), [2016](#ref-eugdpr))

Suppose Ufer improves $q$ from $.50$ to $.75$ for 10,000 benchmark notices. The gross improvement is $12,800$. Local verification costs $2,800$, leaving $B_U=10,000$. The provider incurs $8,000$ and gains $1,000$ internally. Viable fees run from $7,000$ to $10,000$. If expected burden beyond those two firms is $4,000$ and is a distinct real resource effect, social value is $-1,000$. Sharing fewer fields, computing locally or changing the purpose can change the fee range, $q$, and the external burden. Broad access by itself does not move cash or authority to the people incurring that burden.

#### Access regimes are investments

A bilateral agreement can name the source, purpose, audit evidence, completed delivery, revocation and exit. A governed data space can lower recurrent contracting costs by supplying shared identity, semantics and dispute paths. A public release can permit a broader class of legitimate reuse under stated terms, using safe fields, appropriate granularity and a correction route. It still needs funding, reliable publishing and known scope. Rapid updates benefit consumers that can act before a deadline. Test an authorized and revoked recipient and evidence of an independently correct transfer before counting coverage. ([European Union 2023](#ref-eudataact), [2019](#ref-euopendata2019); [World Wide Web Consortium 2024a](#ref-w3cdcat))

#### Exercises · [Worked solutions](#solutions-20) {#exercises-20}

**20.1.** With the worked figures, suppose a narrower release cuts external cost to $1,000$ without affecting the parties' costs and benefits. Compute social surplus and an equal private-surplus split between the participating firms.

**20.2.** Compare a static public aggregate useful to 30 researchers at $300$ each after each user's variable cost, with $10,000$ of annual operating costs. A compliant dynamic release supports 55 at the same value and costs $14,000$. Compute incremental total value and explain adoption uncertainty.

**20.3.** Describe a term that verifies quality effort and one covering a provider exit. Specify which term mainly changes feasible $q$, which changes incentives and which evidence supports them.

## Part IV · Data Engineering and Technical Layers

Locate the actual reliability, timing, cost, and integrity guarantees of usable evidence.

### Self-Service Platforms and Technical Layers {#ch-platforms}

Each of several domains can build a path from source to a usable observation. A common platform supplies repeatable publication, authorization, cataloguing and restoration. Its fixed work can serve more than one domain, and its capacity and failure dependencies are shared. Let $j$ index domain decision populations.

#### Platform costs and admissible use

Local operation costs $F_j$ in domain $j$ and supports usable coverage $q_{Lj}$. A common path costs fixed $F_P$ plus domain-specific adaptation and support $f_j$ and provides $q_{Pj}$. With a matched usable gain $G_{{\rm good},j}-G_{0j}$ and common variable costs, the resource difference is $$
W_P-W_L = \sum_j
\left[N_j(q_{Pj}-q_{Lj})(G_{{\rm good},j}-G_{0j})+F_j-f_j\right]-F_P .
$$ Each term follows the decision account. It is an incremental gain only where both sides can operate at the stated rights and service. If the common path changes semantics or action costs, compare its actual $G$ directly. ([Reis and Housley 2022](#ref-reishousley2022); [Uttamchandani 2020](#ref-uttamchandani2020); [Serra 2024](#ref-serra2024))

For $n$ identical domains let $N_j=5,000$, $q_L=.75,q_P=.80$, $G_{\rm good}=5.12$, $G_{0j}=0$, $F_j=14,000$, $f_j=5,000$, and $F_P=50,000$. Each participating domain accounts for $1,280$ more gross action value and $9,000$ of savings in duplicated work before fixed platform cost. The common path leads when $n(10,280)>50,000$, first at five domains. At three it loses $19,160$ before other service effects. Financing and mandatory interoperability can justify other choices, which require their own comparison.

![Realizable coverage depends on the full path of production, authorized serving, and use by decision makers.](../Figures/07-technical-layers.png){#fig-layer-path width="93%"}

#### Match workloads to actual guarantees

A warehouse query can serve analysis with scan-oriented computation. An operational transaction needs evidence of the current committed state and any constraint on the next action. A lakehouse or table format may support versioned analytical observations. A virtual layer can expose a shared interface to heterogeneous data. The user of each path still needs tested identity, business meaning, release and recovery. A platform design allocates compute, serving, and governance across these boundaries. ([Armbrust et al. 2021](#ref-armbrust2021); [Apache Iceberg, n.d.](#ref-iceberg); [Data Layer Project 2026](#ref-datalayer2026))

If a shared peak engine has 160 usable units per second, a lookup may require 110 units, recovery 15 and a certified report 12. An export that needs 30 cannot run at full size with the others, since only 23 remain. Delaying the export can preserve the action profile. A staffing or deadline change alters the economic loss. Do not count both nominal service promises as $q_P$ unless they can hold under the same demand. Rehearse a permitted and revoked use, service under contention, and recovery after lost platform state.

#### Exercises · [Worked solutions](#solutions-21) {#exercises-21}

**21.1.** If the common path has lower coverage than local operation by $.03$ per domain, compute the smallest $n$ where it leads under the same fixed and per-domain costs.

**21.2.** Five otherwise identical domains adopt the original common path. An expected shared outage imposes $4,000$ of additional real cost, occurring in the same annual account. Which route now has greater expected value?

**21.3.** A service provides historical dashboards and immediate decisions on actual bookings. Specify which layer must substantiate timeliness and authority for each, and a check for shared contention.

### Databases, Transactions, and Consistency {#ch-database-systems}

Two handlers see one remaining review slot and each has a legitimate high-value case. At the moment of reading, both individual choices look eligible. The joint feasible set contains at most one accepted reservation. The constraint belongs where the effect commits.

#### Concurrency and the value of coordination

Let $a_i$ stand for an actual accepted assignment. If only one slot exists, $\sum_i a_i\le1$. A store that permits two reservations after concurrent reads of a stale counter changes the physical outcomes, even if a policy $\pi$ was specified within the feasible set. Under snapshot isolation, writes to distinct reservation rows can both commit unless a shared invariant is enforced. A serializable transaction or an atomic update of a protected budget row can make the choices equivalent to a legal order for this invariant. Timing and independent failure assumptions determine whether a remote service can verify that outcome. ([Bailis et al. 2014](#ref-bailis2015); [Kleppmann and Riccomini 2026](#ref-kleppmannriccomini2026))

To compare architectures on a boundary where excess action is allowed and compensated, suppose $M$ decision windows have overlap probability $h$. One candidate is extra during an overlap. It would have expected benefit $\bar v_{\rm extra}$ from the action alone and cause real additional loss $L_c$ in displaced work or recovery. A stronger control removes that action, recovers no other benefits, and has extra cost $K_c$. Its net advantage is $$
Mh(L_c-\bar v_{\rm extra})-K_c .
$$ If the second candidate could never be served, charge only actual effects, such as a failed appointment and rescheduling. If overcommitment is prohibited, use the payoff only to compare admissible methods of enforcing the constraint.

For $M=1,000,h=.10$, let the average increment from the extra action in an overlap be $64/3$ dollars, the benchmark positive-class average. Overbooking causes extra loss $L_c=60$. The gross avoided loss is $100(60-64/3)\simeq3,867$. At $K_c=2,600$ the control is preferable by about $1,267$. If waiting for coordination loses $900$ of separately verified action benefit, it reduces that advantage to about $367$. The practical choice involves reader staleness and write atomicity as different concerns.

#### Evidence at the commit boundary

For a known outage, a read may lawfully show a prior snapshot with its age while an authoritative reservation waits. A formal partition trade-off depends on the specified availability and consistency model. A local commit log can preserve accepted order under stated replication assumptions. A second service needs its own outcome evidence. Retry with a stable action identity, verify the recorded outcome after timeout, and permit a replacement only under current authority and safe effect rules. ([Gilbert and Lynch 2002](#ref-gilbertlynch2002); [Ongaro and Ousterhout 2014](#ref-raft2014); [OpenDataFabric Project 2026](#ref-odf2026))

Choose storage layout for intended transactions and queries. A row-based lookup can use a selective index and enforce a write constraint. Column scans often help aggregation of a few fields. The plan that reads fewer bytes preserves value only if it returns equivalent state and scope under a comparable deadline. Include index maintenance, reconciliation work and operational risk in the assessment. ([Codd 1970](#ref-codd1970); [Kleppmann and Riccomini 2026](#ref-kleppmannriccomini2026))

#### Exercises · [Worked solutions](#solutions-22) {#exercises-22}

**22.1.** With $M=1,000$, $\bar v_{\rm extra}=64/3$, $L_c=60$, and $K_c=2,600$, find the break-even overlap frequency. Ignore incremental delay.

**22.2.** Only one of two concurrent positive cases can be served. Their posteriors are $.75,.55$. Calculate the best allocation and loss if the weaker case obtains the only slot first. State when the higher priority can be guaranteed.

**22.3.** A booking times out after submission during an outage. Design the smallest test that establishes whether it has accepted twice and what the user knew at the time.

### Analytical Modeling, Snapshots, and Histories {#ch-analytical-models}

The true resource value of a decision can remain stable while the reported estimate of $V$ changes. Fact grain and observation time determine which aggregate can estimate the intended input to the payoff.

#### Joins change arithmetic when the grain is wrong

Let $P_{ih}$ be payments for claim $i$ and item $h$. The intended paid amount at a cutoff is $P_i=\sum_h P_{ih}$ over distinct eligible transactions. Suppose the case has $m_i$ separate attachments and the analyst joins all attachment and payment rows on claim ID. The join repeats each payment once per eligible attachment. For cases with $m_i\ge1$, $$
\widehat P_{\rm join}-P_{\rm true}
=\sum_i m_i P_i-\sum_i P_i=\sum_i(m_i-1)P_i .
$$ With zero attachments, an inner join instead omits the entire claim and a left join has a different count. Pre-aggregate at declared grain, then join authoritative projections. ([Kimball and Ross 2013](#ref-kimballross2013); [Linstedt and Olschimke 2015](#ref-linstedt2015))

For one claim use two payments of $80$ and $120$ and three attachments. The join creates six rows and sums to $600$. The true amount of paid resources is $200$. Suppose a validated intervention model in a special use gives conditional avoidable cost equal to $.05 P_i$ and an intervention consumes $12$. With correct evidence this increment is $10-12=-2$ and ordinary handling is preferred. The wrong input implies $30-12=18$ and the fitted rule intervenes. The bad join creates a $2$ actual expected loss in that case, even though its own model ledger reports $18$ gain. Do not infer the percentage relation from payment data alone.

#### A snapshot is an observation at an identified time

Transaction facts and balances have different additive properties. Daily end balances $200$ and $240$ can give $440$ dollar-days under one-day step conventions. They cannot establish $440$ in paid transactions. The difference $40$ is a net balance change, possibly reflecting revisions, cash and other movements. A claim-level status on a given date is a different object from a run of observations as lookbacks. Conformed dimensions and explicit periods allow comparisons across domains while preserving differences in grain. ([Kimball and Ross 2013](#ref-kimballross2013); [Apache Iceberg, n.d.](#ref-iceberg))

In a late correction, changed valid-time status does not establish that the handler knew the information. An authorized product can retain business observation rows and mappings even after expiry of technical table snapshots. To test economic performance, reproduce eligibility, input attributes and recorded version at the action's notice date, then handle corrected outcomes on a separate defined evaluation boundary. Document which facts can be safely restored if old physical snapshots are gone. ([OpenDataFabric Project 2026](#ref-odf2026); [World Wide Web Consortium 2013](#ref-w3cprov))

#### Exercises · [Worked solutions](#solutions-23) {#exercises-23}

**23.1.** Claim A has $P_A=300$ and four attachments. B has $P_B=200$ and one. Find correct and naïve summed payment and the resulting actions under $.05 P_i-12$ for each claim. Report actual gain of the naïve policy.

**23.2.** A historical close contains balances of $30,000$ and $15,000$ at date 0 and $34,000$ and $12,000$ at date 1 for two domains. Reconcile change and give a separate quantity if adding across dates is useful.

**23.3.** A correction published in June changes a May event and no physical May file snapshot remains. Specify evidence capable of reproducing the view available at the May decision, and the fields to keep for a restatement.

### Data Virtualization and Semantic Serving {#ch-virtualization}

For many cases a live query reaches the current source, and a retained view can serve a version that is fast enough but less relevant. The architecture comparison changes usable coverage, value conditional on timely lawful delivery, and cost. It can also change the underlying rights.

#### Compare routes using the same actual decision

Let a route $j$ have eligible coverage $q_j$, gross value of a usable result $G_{{\rm good},j}$, ordinary fallback $G_0$, and incremental cost $K_j$. With state-independent usable coverage under the stated class and an unchanged fallback, $$
W_{\rm live}-W_{\rm retained}
=N[q_L(G_{{\rm good},L}-G_0)-q_R(G_{{\rm good},R}-G_0)]-(K_L-K_R).
$$ A stale date can change the likelihoods and hence the value of use. An unauthorized answer is outside the acceptable action set. An unreliable release cannot be valued as eligible service merely because the customer received a response.

Suppose $q_L=.80,G_{{\rm good},L}=5.12$, and $q_R=.95,G_{{\rm good},R}=4.20$. Assume $N=10,000,G_0=0$ and valid use of both. Live and retained produce $4.096$ and $3.99$ per eligible notice. Live is worth $1,060$ more annually before costs. If it costs $2,000$ extra, the retained route leads by $940$. If the operation instead requires a current authorization predicate evaluated at the moment of use, either route can serve only if its enforcement meets that requirement. A historical reported experiment can retain the old operative data and permissions as audit evidence under an independent authorized review.

#### Push computation and preserve permission

A virtual query can push a supported filter, projection or aggregation to the source. It helps if equivalent units, nulls, identities and time predicates are established. A plan moving less data changes operating cost. If the smaller extract crosses a prohibited boundary, a low-cost plan is inadmissible. Measure ordinary latency, concurrent source load, current grant enforcement and replay fidelity. Cache renewal and revocation tests must check which paths real consumers can use. ([Gardner 2025](#ref-gardner2021); [Data Layer Project 2026](#ref-datalayer2026); [OpenDataFabric Project 2026](#ref-odf2026))

The logical offer can route routine inquiries to a live projection and signed reports to a certified version. Each request records the observation time or freshness state, version, audience and validated purpose. An authorized degraded mode can return a narrowly scoped older answer whose lower value has been priced. If the correct response is "temporarily unknown," count the lost opportunity on the eligible denominator. The consumer must be able to tell from the interface what route produced the result.

#### Exercises · [Worked solutions](#solutions-24) {#exercises-24}

**24.1.** Keeping the original costs and the retained route, find the live coverage required to justify the extra $2,000$ annually. Hold the value per usable result fixed.

**24.2.** A query transfers $500,000$ rows of 200 bytes, retains 8%, and projects to 48 bytes at the source. Find transfers before and after. Name a data condition that must hold for the cost saving to affect $W$.

**24.3.** A cache still has a case result updated at 09:00. A partner's authority expires at 09:30 and it requests the case at 10:00. Show which term of the comparison changes and how a test would expose incorrect reuse.

### Data Integration and Engineering {#ch-integration}

A batch policy waits for a common cutoff. An incremental policy can make the observation available as soon as its current version passes the relevant checks. Both routes use the contact decision. Delivery time changes which cases receive useful evidence and the value of contact when it arrives.

#### A cutoff has an option cost

Let $q(t)$ be the fraction of cases with qualified evidence by time $t$. Hold the likelihoods among qualified evidence fixed and assume failures have ordinary fallback. A once-only publication at $t$ yields, in the region where calls are justified only on positives, $$
G(t)=q(t)\big[p\alpha V_t-c\,\Pr(S=+)\big].
$$ When the positive contribution crosses zero, use the appropriate feasible optimum. A source may be more complete later while the call is less useful. A real time-to-action model values both margins.

Suppose qualified fractions at 5, 10 and 20 minutes are $.72,.90,.96$, with $V_t=50,44,34$, respectively. Under the reference likelihoods the positive contributions at those dates are $5.12,4.16,2.56$. One common release gives $3.6864,3.744,2.4576$ per eligible notice. Ten minutes is the best of these three before different release costs. If incremental delivery can use qualified first arrivals in each time band, independently of prior action, the value is $$
.72(5.12)+(.90-.72)(4.16)+(.96-.90)(2.56)=4.5888 .
$$ Each case enters once at the first qualifying time. The improvement over ten-minute batch service is $.8448$ per case. At $N=10,000$ it can fund up to $8,448$ of incremental safe operation. With $6,000$ of added costs, the option is worth $2,448$. Timing can also change classification. In that case compute conditional value by band rather than assume the benchmark likelihoods.

![Expected gross value under three common cutoffs and delivery as qualified evidence first arrives.](../Figures/33-model-releases.png){#fig-release-value width="93%"}

#### Release semantics preserve the mathematics

A transactional outbox can join a source write to its intent to publish. A log or change feed can carry committed inserts and corrections, with snapshot and change order explicitly related. Retries reuse an identity. A late observation can be a new valid fact rather than a repeat request to perform an old action. Event time describes when the fact occurred, processing or record time describes when it could be used, and a watermark states a model of completeness. A trigger decides when to publish. It is the contract to consumers and effect authority that decide whether a revision carries a new observable choice. ([Akidau et al. 2015](#ref-akidau2015); [Akidau, Chernyak, and Lax 2018](#ref-akidau2018); [Bellemare 2023](#ref-bellemare2023); [OpenDataFabric Project 2026](#ref-odf2026))

A successful empty extraction and a failed refresh have different implications for the denominator and authority of a decision. A durable publisher records observation identity, effective scope, status and used source. Test a half-open window at its boundary, correction and replay, and exclusion of a second effect under the same intent. A decided case may retain original evidence even if the derived aggregate is corrected. ([OpenDataFabric Project 2026](#ref-odf2026); [A. Jones 2023](#ref-jonescontracts2023))

#### Exercises · [Worked solutions](#solutions-25) {#exercises-25}

**25.1.** At ten minutes, for the once-only route to match the five-minute result, find the minimum $q(10)$ at $V_{10}=44$ with the other inputs unchanged.

**25.2.** Suppose incremental delivery needs $10,000$ of additional annual cost and the evidence and decision comparison remain fixed. Find minimum scale for it to break even against the ten-minute batch.

**25.3.** A correction concerning a case in the first time band reaches the processor after a call. Define an observation event and effect identity that let a reviewer distinguish updated evidence from a duplicated action.

### Data Quality, DataOps, and Reliable Operation {#ch-dataops}

A release validates a new calculation before users depend on it. Quality checking has value if it changes which releases are accepted or lowers the cost of repair. Let the candidate be good with probability $1-p_D$ and defective with probability $p_D$. Compared with retaining the old product, a good release earns $B>0$ in expected net decision gain over its authorized scope, whereas a defective one loses $L_D>0$. Stopping gives zero incremental gain under the stated comparator.

#### Value of a release gate

Let $\Pr(\text{pass}\mid\text{good})=\eta_G$ and $\Pr(\text{pass}\mid\text{defective})=\eta_D$. The passes-only gate gives expected value $$
(1-p_D)\eta_G B-p_D\eta_D L_D-K_{\rm test}.
$$ If both outcomes can be used optimally, compare zero with the value contribution of each outcome, exactly as with $g(s)$ in [Chapter 1](#ch-information-value). The same rule requires the test and its costs to fit the deadline and independent assurance requirements.

Use $p_D=.10$, $B=8,000$, $L_D=40,000$. Immediate release earns $.90(8,000)-.10(40,000)=3,200$. A controlled check has $\eta_G=.95,\eta_D=.20$. The pass contribution is $6,840-800=6,040$. The fail contribution is $360-3,200=-2,840$. Optimal use of the check releases passes and holds failures. With $K_{\rm test}=1,200$, expected value is $4,840$, an improvement of $1,640$ over immediate release. Some quality gates have separate mandate. For example, incorrect unauthorized disclosure can require a stop even if paying for a test would appear expensive under a dollar model.

#### Specify what each check establishes

A row-count and an independent total can both pass after a join assigns cases to the wrong entity. A schema test can miss a change in unit. A successful latest load says little about historical restore. Release evidence ties tests to intended use and the same code, policy and snapshot that will be made available. Reconcile record counts, freshness, known examples, cross-system grants and case-level consequences. If a valid success criterion counts incomplete or permission-invalid responses as failures, use that definition for the service budget. High-impact invalid authorizations need their own control and incident review. ([Trewin 2022](#ref-trewin2021); [Southekal 2023](#ref-southekal2020); [Beyer et al. 2016](#ref-sre2016))

Consider 2,500 eligible requests and $q^\star=.992$. The allowed count of failures is $20$ at that boundary. Fourteen failed reads and nine distinct invalid grants consume 115% of that count. Correcting a reporting number does not restore service for affected consumers. Record active paths, consequences, who owns correction and acceptance, and the evidence of a candidate revision promoted under the rule.

#### Exercises · [Worked solutions](#solutions-26) {#exercises-26}

**26.1.** Find the maximum affordable test cost in the release example. Give the posterior probability of defect conditional on pass.

**26.2.** Hold the good pass rate fixed and increase the defective pass rate to $.50$. With testing cost $1,200$, evaluate the best use of the two outcomes and its net value relative to direct release.

**26.3.** A pipeline passes aggregate totals after a compatible change but sends a user the wrong regional classification. Design and cost a better gate in terms of $\eta_G,\eta_D$ and $L_D$.

### Performance and Economics of Data Platforms {#ch-platform-economics}

Two supported platform plans can price a request differently and meet different tails of the service distribution. Count requests eligible for the decision, including timeouts and safe refusals, and distinguish permitted abstention from failed service where the promise requires an answer.

#### A financial and service crossover

Let plan $j$ cost $F_j+Nk_j$ and produce $q_j$ usable results with the same conditional gain $G_{\rm good}$. Under ordinary fallback and the benchmark independence conditions, $$
W_B-W_A=N[(q_B-q_A)(G_{\rm good}-G_0)+k_A-k_B]-(F_B-F_A).
$$ If the bracket is positive, it gives the increase in net advantage for each eligible request up to the point where performance or unit cost changes. It reflects success and spend at the same functional unit. A cost per completed call answers a different question.

Use $F_A=12,000,F_B=24,000,k_A=.45,k_B=.30,q_A=.72,q_B=.90,G_{\rm good}=5.12,G_0=0$. The per-eligible improvement is $.18(5.12)+.15=1.0716$. The crossover is about $11,198$ eligible requests. At $N=10,000$ the alternative with higher fixed investment loses by $1,284$. Faster service beyond the user's last decision time has zero deadline value under this simplified objective. Its ordinary latency, cost and competing workloads can still matter. ([FinOps Foundation, n.d.](#ref-finopsunit), [2025](#ref-focus2026))

Suppose 1,000 finished jobs include 990 that finish by the deadline, and 250 eligible jobs never return. Observed timely completion is $990/1,250=.792$. The completed-job fraction $.99$ cannot be used as $q$ in the economic comparison. Similarly a cost estimate per finished execution needs to account for failed work, storage, recomputation and retained evidence. Under binding service assurances, a plan can be precluded by peak behavior despite strong average cost.

#### Allocate the footprint at a declared scope

Account for fixed shared capacity and measure whether an extra workload requires new compute, storage or operator support. Internal allocation can change local incentives and least-cost use. An attributed charge alone does not remove a consolidated cost. Resource use such as energy can be a separate constraint or an external cost when a defensible valuation and boundary exist. If emissions per accepted response fall from two units to 1.6 while accepted volume climbs by 50%, absolute measured emissions within the same boundary rise by 20%. Review time, shared asset and workload displacement before making a broader claim. ([ISO and IEC 2024](#ref-sci2024))

#### Exercises · [Worked solutions](#solutions-27) {#exercises-27}

**27.1.** At $N=15,000$ compute added annual advantage of B. Give the minimum $G_{\rm good}-G_0$ for B to win at that volume.

**27.2.** A release has 9,500 timely eligible outcomes and 500 additional completed late jobs, plus 2,000 missing jobs. Find the fraction that would be reported from completed jobs and the actual timely eligible fraction.

**27.3.** A common service allocates $30,000$ to one domain using request count. That domain can cut measured requests by moving a batch elsewhere and retaining protected copies. Describe incremental cost and evidence before deciding.

## Part V · Data Mesh, Governance, and Institutional Trust

Compare ownership and permission regimes under shared costs, correlated failures, and explicit limits.

### Data Mesh as an Organizational and Architectural Design {#ch-data-mesh}

Data Mesh changes who operates an analytical product. The common decision model gives two channels through which that matters. Locally held evidence can become usable faster or with fewer errors, increasing $G$. Managing more autonomous products can affect fixed operating, coordination, and verification costs in $K$. Authority and incentives determined in Parts II and III still constrain implementation. ([Dehghani 2020](#ref-dehghani2020), [2022](#ref-dehghani2022))

#### A matched comparison

Consider $n$ equal domains with 5,000 eligible cases each and ordinary fallback. Central operation uses $q_C=.70$ and $G_{{\rm good},C}=5.12$. On a mesh, the domain changes $\beta$ from $.10$ to $.08$ while preserving sensitivity and the positive-only rule. Its gross usable value is $5.12+(1-.20)(12)(.02)=5.312$. With $q_M=.85$, the improvement per domain is $$
5,000[.85(5.312)-.70(5.12)]=4,656.
$$ This is value of real interpretation and timing, conditional on the comparable scope. It must be measured after users and producers actually take on their roles.

Let each connected domain pair supply a comparable coordination task. For the illustration take a full network of $m=n(n-1)/2$ pairs and annual costs in thousands $$
K_C=45+14n+1.4m,\qquad K_M=80+13n+.8m.
$$ The valuation including service gains gives $$
W_M-W_C=(4.656)n-(K_M-K_C)=5.656n+.6m-35.
$$ At five domains this is $-.72$ thousand. At six it is $7.936$ thousand. A crossover in an organization depends on actual obligations, service and relationship graph. For a graph with little interdomain reuse and a weak self-service path, local autonomy can cost more. The four Data Mesh principles connect domain ownership, product discipline, a common platform and federated governance. They supply hypotheses about which terms change, and the parameters still need evidence. ([Bode et al. 2023](#ref-bode2023); [van Eijk et al. 2024](#ref-vaneijk2024))

![Domain owners supply analytical products on shared platform capabilities and agree on cross-domain rules.](../Figures/06-data-mesh.png){#fig-model-mesh width="93%"}

#### Compare gains with a hybrid

A hybrid can keep central assurance for regulated aggregates while moving source interpretation close to two domains with long delays. Evaluate $q_j,G_{{\rm good},j},K_j$ by use and add common costs once. Estimate changes in pair obligations on the actual graph, including secondary consumers and exceptions. Product responsibilities need support and true rights. Where producer effort is hidden, verify that domains can meet obligations and are willing to fund the required work. A lower theoretical cost at six domains gives no independent right to withdraw the central recovery path.

#### Exercises · [Worked solutions](#solutions-28) {#exercises-28}

**28.1.** At $n=6$ assume only five pairs need the listed coordination service. Compute the mesh advantage under the remaining assumptions.

**28.2.** At $n=6$ and a full network, suppose the mesh produces the same $\beta$ as the central service while retaining $.85$ timely coverage. Compute the advantage.

**28.3.** A hub claims success from publishing products earlier while domain teams assume support cost will be paid centrally. Propose a pilot that can estimate $q_j$, $\beta_j$ and financing and compare each with a hybrid.

### Operating and Evolving a Data Mesh {#ch-mesh-adoption}

A common claims-readiness interface has little value to one domain when its counterpart keeps a private meaning and publication route. Adoption is therefore an economic decision under expected action by others. Let each domain choose $e_i\in\{0,1\}$, where 1 is investment in the standard and its support. Here effort is observable after commitment. Value can fall if the expected complementary release never arrives.

#### Two implementation equilibria

Each adopter pays $3,000$. Its local incremental benefit $B_i$ is $1,000$ when it adopts alone. When the other also adopts, it earns $4,000$ through timely authorized evidence and avoided reconciliation. A nonadopter receives zero in this simplified example, with ordinary work unchanged. The incremental payoffs in thousands are

| First domain | Second stays | Second adopts |
|--------------|-------------:|--------------:|
| Stay         |      $(0,0)$ |      $(0,-2)$ |
| Adopt        |     $(-2,0)$ |       $(1,1)$ |

Both stay and both adopt are Nash equilibria. Given the other stays, adopting reduces local value. Given the other adopts, adoption adds value. Joint adoption earns $2,000$ more than the no-adoption equilibrium. In a one-shot simultaneous model, if each expects the other adopts with probability $x$, adoption is a best response when $$
\Delta U_i = 1{,}000x-2{,}000(1-x)\ge0,
\qquad\text{or equivalently}\quad x\ge 2/3 .
$$ A staged commitment for two adopters, a guaranteed shared interface, or appropriately funded conditional support can change the equilibrium at lower real cost than indefinite subsidies.

The benefits $B_i$ can be estimated with the maintained terms of the common model. For example $B_i=N_i(q^{\rm both}-q^{\rm neither})(G_{{\rm good},i}-G_{0i})$ plus distinct avoided coordination work. Extra adaptations, lost time and validated support cost belong in the resource account. A transfer can affect participation. Paying a bonus on registration alone changes the effort problem if published entries are unusable. ([Dehghani 2022](#ref-dehghani2022); [Perrin and Broda 2024](#ref-perrinbroda2024))

#### Stages that can be observed

A pilot begins with producers and recipients whose interfaces can be exercised. A personal draft, a domain release and a company-supported product entail different verification, rights and recovery commitments. Promotion does not itself enlarge every underlying entitlement. Measure time to an eligible accepted change and consumer rework, and test active and old dependencies. A catalog of intended recipients is an input to adoption. Real reuse in ordinary and degraded conditions supplies evidence of $q$ and benefit. Carry authorization, funded support and a retirement path with the product. ([Olesen-Bagneux 2023](#ref-olesen2023); [van Eijk et al. 2024](#ref-vaneijk2024); [Data-Masterclass 2026b](#ref-sovereignos2026))

![Policy publication can support operational service and certified reporting with different deadlines and permissions.](../Figures/15-mesh-dependencies.png){#fig-mesh-adoption-path width="93%"}

#### Exercises · [Worked solutions](#solutions-29) {#exercises-29}

**29.1.** Suppose a guaranteed temporary bridge raises an isolated adopter's gross benefit to $2,200$ while leaving joint benefit unchanged. Find the new adoption threshold in expected probability $x$. Give the bridge's real resource cost condition if it is used only to coordinate the switch.

**29.2.** An internal transfer of $2,100$ is paid only for the first real adopter, regardless of the other's decision. If adoption follows sequentially and the second can observe the first's fully implemented service, describe the outcome. State one condition that makes the forecast invalid.

**29.3.** A prior product version has a live committee, a partner export and a past signed report as consumers. Design a transition whose evidence can substantiate adoption and safe withdrawal.

### Federated Governance and Executable Rules {#ch-federated-governance}

A federation approves ordinary contact for cases with an active purpose and role. A domain can use specialized evidence. Common policy and current local conditions together determine the feasible set $\mathcal A_\Gamma(s,x)$, where $x$ describes the requested operation, identity, jurisdiction, scope and effective time.

#### Compute over admissible operations

Let $A_C(s,x)$ and $A_D(s,x)$ denote operation sets under mandatory common and domain rules. When both apply, ordinary execution requires membership in the intersection. In the simple case with ordinary handling always feasible, $$
a^*(s,x)=\mathbf 1\{Vp_{s,x}-c>0\}
          \mathbf 1\{1\in A_C(s,x)\cap A_D(s,x)\}.
$$ If right to act is informative about $\theta$, the posterior inside the permitted set must condition on the scope as well. If a legal duty requires action the set need not include 0. No positive monetary score creates new permission. A higher authority may approve a lawful exception under its existing rule and give it a version, scope and expiry. ([Dehghani 2022](#ref-dehghani2022); [Rose et al. 2020](#ref-nistzerotrust2020); [European Union 2016](#ref-eugdpr))

Suppose Ufer's signal is equally useful across identity roles, and the proposed action has valid scope on $.80$ of its eligible opportunities, independently of signal and state. With $G_0=0$ and the perfect-enforcement feasible policy calling approved positives only, $G=.80(5.12)=4.096$. The $.20$ excluded mass may have useful evidence in the abstract. It cannot be counted as deployable benefit under this policy. Assume an outdated copy of the authority produces false denials on one eighth of permitted cases, independent of evidence, and no wrong grants. Then effectively permitted coverage is $.70$ and $G=3.584$. Correcting the stale denial reduces lawful lost decision value by $.512$ per eligible notice. At 10,000 notices it can fund up to $5,120$ in improvement under this simplified comparison. Repair is evaluated against current authority.

#### From policy text to actual effect

A trusted enforcement point evaluates current identity and precise operation. A catalog result or an exploratory role can authorize a different action from export or record mutation. A rule check needs observable input and output and trace evidence of policy version. Potential constraints include revocation latency, data retention and independent authorization for exceptions. A signed report, a partner release and an agent call can read a common product and face different execution rights. Test each real path, including the cached and restored cases. Rights held before a correction belong to the historical audit question. A current decision follows current rules. ([Data-Masterclass 2026b](#ref-sovereignos2026); [World Wide Web Consortium 2013](#ref-w3cprov))

#### Exercises · [Worked solutions](#solutions-30) {#exercises-30}

**30.1.** An improved access route is permitted for $.90$ of eligible cases but operational enforcement erroneously blocks 10% of permitted cases. With the earlier assumptions, compare lawful $G$ with perfect enforcement at $.80$ and find the extra value per 10,000 notices.

**30.2.** A product has two authorized scopes with conditional gains of $6$ and $3$ per usable opportunity and volumes 4,000 and 6,000. A version fault wrongly blocks $.20$ of the first and $.10$ of the second, independently of effects. Find legitimate lost gain. Explain what would change if the second scope were legally denied.

**30.3.** A local exception expired before a rerun of an automated export. Design a comparison of the operative policy and the audit record that uses the original version.

### Privacy, Security, and Fairness {#ch-privacy-fairness}

Two groups see the same signal system. Prevalence, reliability, consequence and access can differ. The action value remains $g(s)$ within a defined group, but the available service and how burdens are distributed need separate consideration. Some decisions involving people have binding rights independent of resource gain. ([Obermeyer et al. 2019](#ref-obermeyer2019); [Article 29 Data Protection Working Party 2018](#ref-edpb2018); [European Union 2016](#ref-eugdpr))

#### A matched error rule yields different feasible allocations

For group $j$ keep $V=50,c=12$, $\alpha=.70,\beta=.20$, and let $p_A=.25,p_B=.10$. Then $$
p_{+,j}=\frac{p_j\alpha}{p_j\alpha+(1-p_j)\beta}.
$$ Positive masses are $.325$ and $.25$. Posteriors are $7/13$ and $.28$. Thus conditional gains per positive are about $14.923$ and exactly $2$. Unconditional contributions per member are $4.85$ and $.50$. Threshold and capacity comparisons use gains per relevant action, whereas consolidation multiplies by volume. Matched sensitivity and false-positive rates of the evidence system are compatible with different predictive values. If an allocation limits offers by group, measure rates of the **actual** policy separately from the evidence rates.

There are 5,000 members in each group and 1,000 optional contact slots. Assume burdens and independent effects fit the benchmark and positives are the only candidates. There are 1,625 A positives and 1,250 B positives. The unconstrained payoff rule uses all slots on A, generating about $14,923$. A defined service obligation may require at least 400 B offers. With that restriction the policy allocates 600 to A and 400 to B, earning about $9,754$. The difference of $5,169$ is the opportunity cost of the restriction in this model, given the supplied payoffs. It is not a measure of the restriction's social value. Access, exposure to mistaken flags and the opportunity for correction are part of the actual institution. Rights deadlines or budget may make options outside the example infeasible. ([Institute of Internal Auditors 2024](#ref-iia2024); [Tabassi 2023](#ref-nistai2023))

#### Why subgroup measurement matters

A historic label can undercount need where people are less able to submit documents or complete claims. Such a process changes $\ell_\theta(s)$ and inferred $p_j$ before any threshold is applied. Test a valid criterion, missing population and substantive recourse. Assess whether adding a sensitive feature is authorized and necessary and observe unequal burdens on the same people. Status as a permissible fairness-audit datum is purpose-specific. Confirm who can reconsider a decision using appropriate evidence and time. A measured rate in a proxy class is insufficient to claim fair access to real opportunities. ([Obermeyer et al. 2019](#ref-obermeyer2019); [European Union 2016](#ref-eugdpr))

#### Exercises · [Worked solutions](#solutions-31) {#exercises-31}

**31.1.** In the example, find the expected number of actual type-one cases receiving calls with and without the B-contact floor. Keep all other assumptions.

**31.2.** Let each group need at least 300 positive contacts out of 1,000. Find the payoff-maximizing slot assignment and total modeled payoff. Explain the assumption under which the remaining slots all go to A.

**31.3.** A fairness audit checks contact rates only for completed online applications. Give two differences from the intended eligible populations that can change the conclusion. Design a lawful evidence route to study them.

### Security, Privacy Engineering, and Controlled Sharing {#ch-security-privacy-engineering}

Narrow computation can permit legitimate use of an aggregate or a randomized response. It can also reduce the actionability of evidence. The feasible set now restricts release methods as well as the action that consumes a release. This chapter analyzes a small privacy mechanism and prices its information loss within the common model. ([Near et al. 2025](#ref-nistdp2025); [European Union 2016](#ref-eugdpr))

#### Randomized response and evidence value

Let an analyst see a randomized version of a binary datum $S$. With probability $t\ge1/2$ it reports $S$, and otherwise the opposite. For either possible output, the larger probability divided by the smaller across the two input values is $t/(1-t)$. Thus for a fixed participation slot this one-shot local mechanism protects the binary input with pure privacy parameter $\varepsilon_{\rm DP}=\log[t/(1-t)]$ for $t<1$. This claim concerns the stated mechanism and unit. Publishing identities, participation or correlated records requires its own analysis. Repeated releases can consume a privacy budget. ([Dwork et al. 2006](#ref-dwork2006); [Near et al. 2025](#ref-nistdp2025))

Suppose the input is the benchmark signal. Its processed likelihoods are $$
\alpha'=t\alpha+(1-t)(1-\alpha),\quad
\beta'=t\beta+(1-t)(1-\beta).
$$ At $t=.80$, $\alpha'=.68$ and $\beta'=.26$. With the usual $p,V,c$ the positive masses $.136,.208$ give $g'(+)=.136(38)-.208(12)=2.672$. The negative contribution is $-4.672$. The original benchmark earned $5.12$, so the simplified privacy-preserving observation loses $2.448$ of gross action value per eligible opportunity. Lack of right to use the original marks it infeasible regardless of this amount. A lawful purpose-limited compute service that need not release individual rows can be a third option.

While the rule calls only on processed positives, $g'(+)=12.24t-7.12$. With total data cost of $2$ per opportunity the allowable minimum is $t\ge9.12/12.24$. If the maximum privacy budget is $\varepsilon_{\rm DP}=1$, then $t\le e/(1+e)\simeq.73106$, below the minimum. Under the assumed unit and mechanism, the aggregate release could still serve a different decision with lower cost or different payoff. The two constraints clearly identify why the particular use fails.

#### Other protective mechanisms

Scoped identity and current authorization can define where inspection and export are allowed. A restored backup can reintroduce a revoked or erased record, so test current restrictions before serving it. Synthetic test data can verify workflow and interface behavior. Source-derived models can preserve attributes or patterns, so evaluate utility and disclosure under the actual release construction. Federated learning moves computation and updates across locations, with separate questions about what can be inferred from outputs and who may operate on them. Price the relevant utility in the actual decision, and test protection in the declared scope. ([Rose et al. 2020](#ref-nistzerotrust2020); [McMahan et al. 2017](#ref-mcmahan2017); [El Emam, Mosquera, and Hoptroff 2020](#ref-elemam2020))

#### Exercises · [Worked solutions](#solutions-32) {#exercises-32}

**32.1.** For $t=.75$ compute $\alpha',\beta',g'(+)$ and $\varepsilon_{\rm DP}$. Evaluate the signal at $K/N=2$.

**32.2.** If the privacy cap allows only $t=.70$ and the action scope and conditional values stay fixed, what is the most Ufer can spend per eligible case on this route using ordinary handling as comparator?

**32.3.** Design an authorized check for a restored evidence store after a partner grant and several retention periods expired. Distinguish preserved historical evidence from current permission.

### Provenance, Auditability, and Resilience {#ch-resilience}

During an outage Ufer falls back to ordinary handling. Recovering two hours sooner saves decision opportunities only if the restored evidence and rights meet the original scope. Define recovery time as the interval until a scoped service resumes, and recovery point as the recoverable information cutoff. Both affect what can actually be used.

#### The payoff to reinstating service

Suppose outages occur an expected $m$ times a year, each over a period with eligible flow $r$ per hour. This model assumes separate outages and unaffected fallback. A safe restoration reduces duration from $T_L$ to $T_H$. Timely cases would otherwise provide the same usable decision gain $G_{\rm good}-G_0$. With all eligible cases in the recovered window now served, annual added gross value is $$
m\,r(T_L-T_H)(G_{\rm good}-G_0).
$$ A real design may protect only a right class or certain workload. Multiply by a documented conditional recovery probability or integrate the time-specific gain during the recovered window. An outage at a deadline can have a separate joint cost, as in [Chapter 14](#ch-portfolio). ([National Institute of Standards and Technology 2010](#ref-nistcontingency2010); [Nelson et al. 2025](#ref-nistincident2025))

With four disruptions a year and steady flow of 80 per hour, reducing disruption from three hours to one recovers 640 opportunities. At benchmark gain $5.12$ this is $3,276.80$. If independent rehearsal, support and capacity cost $2,600$ more, annual net improvement is $676.80$. A 90-minute mandatory recovery objective limits feasible alternatives separately. An application can display a screen within the hour while only showing evidence before a required point. That by itself does not resume a usable service.

#### Reconstruct instead of rewriting history

A missed or disputed approval needs its own observation time, product release and effect record. At 13:15 the service fails. Restoring to a 12:50 snapshot leaves a 25-minute point gap. Reconciliation of an independently authorized journal through 13:10 reduces it to five minutes. A 20-minute point target is met only after validating that journal and associated grant and interpretation states. Showing the restored dashboard at 14:05 falls within a 90-minute time objective if the usable service is available at that point. The destination's receipt can establish an accepted effect despite an earlier timeout. A recalculation from fresh evidence supports a different conclusion from reconstructing what an actual person could know and do. ([World Wide Web Consortium 2013](#ref-w3cprov); [OpenDataFabric Project 2026](#ref-odf2026); [National Institute of Standards and Technology 2010](#ref-nistcontingency2010))

A reliable route keeps enough authorized version and lineage detail for review, withdrawal and notification, with end-to-end reconciliation before resuming sensitive uses. Rehearse common failures in the source, catalogue, security or model provider rather than only uncorrelated local failures. Price duplicated and missed effects as well as availability.

#### Exercises · [Worked solutions](#solutions-33) {#exercises-33}

**33.1.** If the restoration above covers only 75% of recovered opportunities independently of type, compute incremental value and whether annual cost of $2,600$ is covered.

**33.2.** A failure happens at 15:10. A service displays output at 16:00 from a 14:40 backup, then verified journal reconciliation and permission checks complete at 16:04 through 15:05. Evaluate a 60-minute time limit and 10-minute point limit.

**33.3.** A March update changes the effective January classification of a February case. State the two distinct analytical questions and which evidence supports each.

### Sovereignty, Supplier Risk, and Exit {#ch-sovereignty}

An organization depends on a hosted evidence route. A right to export files can support continuity if it comes with meaningful histories, authorized identities and enough operations to make another route usable. Sovereignty thus changes the feasible continuation policy after a supplier withdrawal or other disruption.

#### Value of a credible exit option

Let $I_X$ be the cost now to make a tested option available. Assume a disruption one year from now has probability $p_X$. Lost value under the incumbent and standby are $L_L,L_H$, including documented costs, upstream dependencies and harm in scope. Under risk neutrality and a common normal outcome, the incremental present value of readiness is $$
-I_X+\frac{p_X(L_L-L_H)}{1+r_d}.
$$ If readiness succeeds with probability $\rho_X$ conditional on the disruption and the remaining outcome equals the incumbent, multiply avoided loss by $\rho_X$. Exit is an operational state with assumptions, not an unconditional property of portable files. It can also be required by policy. ([European Union 2023](#ref-eudataact), [2022b](#ref-dora2022); [Data-Masterclass 2026b](#ref-sovereignos2026))

Take $I_X=30,000$, $L_L=650,000$, $L_H=120,000$, and $r_d=.05$. Tested independent readiness needs $p_X\ge30,000(1.05)/530,000\simeq.05943$. At $p_X=.08$ its expected value is about $10,381$. If one common key or identity authority works in only 75% of withdrawal events under study, the adjusted expected avoided loss is $.08(.75)(530,000)$ before discount. Value falls to about $286$. The scope of acceptable fallback and related risk needs independent evidence.

#### What has to move

Test custody, current grants, semantic and product definitions, signed evidence, pending effects, recovery, supplier contact and people qualified to take ownership. Data residency and secure encrypted backups can be useful components. Effective reversibility also needs recoverable keys and the authority to use data in the new place. A provider-neutral interface can support migration, while tested behavior of downstream tools and models can change. If it carries a pending operation, reconcile it before any otherwise lawful replay. ([European Union 2023](#ref-eudataact); [European Data Protection Board 2021](#ref-edpbtransfer2021); [OpenDataFabric Project 2026](#ref-odf2026))

In a regulated setting refer to the current requirements for the actual entity, service and function. Contractual switching rules and business continuity tests answer separate questions. An independent exit drill gives ordinary and unfavorable cases with compatible outputs under a real deadline. Evaluate what historical authority can be demonstrated and whether the alternative can both allow and revoke actual access. ([European Union 2022b](#ref-dora2022); [National Institute of Standards and Technology 2010](#ref-nistcontingency2010))

#### Exercises · [Worked solutions](#solutions-34) {#exercises-34}

**34.1.** Under the original fully effective standby, annual maintenance of $8,000$ is paid at the end of the year. Compute break-even $p_X$ and expected value at $.08$.

**34.2.** Keep zero maintenance and $.08$ disruption probability. Find the minimum conditional exit success $\rho_X$ for a nonnegative expected investment value.

**34.3.** A migration preserves open-format data but permission logs are readable only by the incumbent and model outputs change under the new provider. Specify two separate tests that justify an estimate of exit value.

## Part VI · Statistical Learning, Generative AI, and Agents

Let learned evidence, verification, delegation, and execution change the action and its consequences.

### Statistical Learning for Decisions {#ch-statistical-learning}

The posterior in [Chapter 1](#ch-information-value) is known in the initial calculation. A learning system estimates it from observations. The choice of loss and test population can now change the operating policy. The costs of data and review still enter $K$, and usefulness depends on reachable action under $\Gamma$.

#### Regret from the wrong decision

Let $p_s$ be the true state probability conditional on the information the actor has, $v(s)=Vp_s-c$, and $a^*(s)=\mathbf 1\{v(s)>0\}$ where both actions are feasible. Let $\hat p_s$ substitute an estimate and let $\hat a(s)$ follow the threshold. In the unconstrained binary case, $$
G(a^*)-G(\hat a)=\mathbb E[|v(S)|\mathbf 1\{a^*(S)\ne\hat a(S)\}].
$$ When decisions agree the difference is zero. When they disagree, the loss equals the gain of the better feasible action relative to the other. The identity reveals why score errors and action errors are not interchangeable. An estimate far off the posterior can cast no economic loss if it stays on the correct side. A small difference can change a marginal choice. For interactions and capacity, evaluate allocation across the cases rather than assume this separability. ([James et al. 2023](#ref-james2023); [Guo et al. 2017](#ref-guo2017))

Suppose four equal-sized evaluated classes have probabilities $.10,.20,.30,.55$. With $V=50,c=12$, conditional action values are $-7,-2,3,15.5$. The calibrated rule uses the last two, giving $G=18.5/4=4.625$. A strictly order-preserving transformation that doubles probabilities up to one gives $.20,.40,.60,1$. Used as though calibrated, it also calls the second class. Its value is $16.5/4=4.125$. Correcting the decision threshold for the transformation would restore the former policy. A benchmark in ranking or accuracy cannot alone show which threshold will be implemented.

#### Determine what can be learned

A label for the receipt of a document can support a classification model. A label for whether action changed an outcome needs a credible design. If predicting an outcome distance, the population squared-error minimizer is the conditional mean. Alternative loss functions can target quantiles relevant to service lateness. A cluster or anomaly score can suggest cases to inspect without establishing a calibrated outcome probability. Use the simplest baseline that gives a meaningful comparison at the intended decision. Hold out people, sites or calendar periods matching future use, align features available by the serving cutoff, and evaluate subgroup and tail performance. ([James et al. 2023](#ref-james2023); [Ameisen 2020](#ref-ameisen2020); [Boehm, Kumar, and Yang 2019](#ref-boehm2019))

For a finite held-out calibration set, split conformal intervals can deliver marginal coverage under exchangeability for the chosen score and procedure. Covering the full population at the nominal rate does not establish coverage by region or under a new data policy. Decisions with a service guarantee can require conditional evidence, a different withdrawal rule, or a separately accepted fallback. ([Angelopoulos and Bates 2023](#ref-angelopoulosbates2023))

#### Exercises · [Worked solutions](#solutions-35) {#exercises-35}

**35.1.** Keeping the four classes, let $c=18$. Find both policies' values and whether ranking agreement protects the threshold choice.

**35.2.** Under the original cost, only one of four equally large groups can receive calls. Assume order is correct and sizes and costs are equal. Compute policy value with the one-group limit and the opportunity cost of excluding the next group.

**35.3.** A fitted risk model is strong on a random split of historical rows, and accounts repeat. Design a stronger temporal and population comparison and name a source that would identify an action effect rather than a score.

### Rules, Predictive Models, and MLOps {#ch-mlops}

Suppose a model estimates the probability of value from a timely call. Training, release, and actual operation use different cutoff and population decisions. Fixing the model's code gives no guarantee that $p$, $\ell_\theta(s)$, $q$, or the actual response to the output stay constant.

#### Diagnosis before retraining

A pure covariate change alters the distribution of observable inputs with a stable conditional outcome given inputs. A pure label shift alters the outcome prevalence with a stable conditional distribution of inputs given outcomes. A change in the conditional outcome mechanism can invalidate a previously calibrated threshold. These descriptions concern different factorizations of a joint distribution, and inputs alone cannot reveal which invariance holds. Recheck effects at the level where the operating choice lives. ([Sculley et al. 2015](#ref-sculley2015); [D'Amour et al. 2022](#ref-damour2022))

Suppose the benchmark $p=.20$ falls to $.10$ while $\alpha,\beta$ and costs stay fixed, and the original policy remains feasible. Then $g(+)=.08(38)-.09(12)=1.96$. Positive cases still have positive expected value, since their posterior $.08/.17$ exceeds $.24$. But $K/N=.80+1.20=2$ on the mature annual plan. With ordinary fallback, full coverage gives $$
W/N = q\,g(+)-K/N = 1(1.96)-2=-.04.
$$ A stable ranking and high service availability do not justify continuation at this mix and cost. If eligibility or actions change underlying outcomes, compare causal and observed prevalence under the relevant policies separately.

#### Selective outcomes and operating evidence

A case reviewed after a high score can supply better follow-up than a case left on ordinary handling. If 1,000 flagged decisions have known outcomes on only 500 and 200 of those pass an independent post-review criterion, the overall pass fraction lies in $[.20,.70]$ without further assumptions. The observed $.40$ is conditional on the reviewed observations. If lower-scoring cases get almost no verification, their true usefulness may be poorly measured. Keep a lawful evaluation arm with adequate follow-up, and record selection and thresholds. Reusing decisions to define training labels can reinforce the prior policy. ([Lakkaraju et al. 2017](#ref-lakkaraju2017); [Perdomo et al. 2020](#ref-perdomo2020))

Carry feature availability, approved dataset and role, model version, decision threshold, fallback, observed completions and the new cause of drift into the service registry. Compare offline features with actual serving values on the same permitted entity and cutoff. A shadow run can estimate output disagreements. A canary with appropriate assignment and controls measures changed actual service. If a necessary input is absent, mark it as absent or route to ordinary review under the tested policy. Restore the last acceptable role and record impact before incorporating a different route.

#### Exercises · [Worked solutions](#solutions-36) {#exercises-36}

**36.1.** At benchmark signal accuracy, for which $p$ does the positive-only route first break even at $q=1,K/N=2$? Verify that the assumed policy is consistent locally.

**36.2.** Out of 1,200 treated-case records, 700 have mature outcomes and 210 pass the relevant quality check. Bound overall pass rate and say when a tighter claim might be justified.

**36.3.** A frozen score is unchanged but a scheduler lowers the review threshold. Specify what a controlled shadow comparison can show and what measured intervention is needed to estimate $W$.

### Generative AI, Assistants, and Agents {#ch-generative-ai}

A model can retrieve supporting evidence, express a result, or propose an action. Its incremental worth comes from changing what a feasible policy does, adding useful evidence at a deadline, or reducing real costs. To choose another model call, put it in the same choice set as ordinary handling, a deterministic query, manual review and any already prepared response.

#### The value of escalation

At an information set $s$, write $p_s$ for the current posterior and $v_s=Vp_s-c$. A further authorized observation $Z$ has posterior $p_{s,z}$. If the deadline and allowed actions do not change, the gross value of another experiment, conditional on $s$, is $$
\mathbb E\big[[Vp_{s,Z}-c]^+\mid s\big]-[v_s]^+ .
$$ The second term is the best action now. If missing output returns to the current route and availability is independent of underlying signal quality conditional on $s$, multiply this difference by the availability of the extra result. Then subtract costs of the extra invocation, verification and change in workflow. If $V_t$ shrinks while waiting, use the continuation calculation in [Chapter 4](#ch-sequential-learning). An explicitly forbidden operation never becomes a feasible action through a generative response. ([Huyen 2024](#ref-huyen2025); [Lewis et al. 2020](#ref-lewis2020); [National Institute of Standards and Technology 2024](#ref-nistgenai2024))

Suppose the first stage identifies a class on which Ufer has $p_s=.20$ and ordinary handling is the best currently feasible action. For each of 2,000 such cases, a separately tested model-plus-evidence route produces the reference signal at qualifying availability $.70$. It costs $2.90$ per attempted escalation, including agreed verification. Then added expected value per escalated case is $.70(5.12)-2.90=.684$. At fixed capacity in this example the route can finance up to $1,368$ of further costs. An authorized deterministic source lookup providing the same evidence for fewer resources would have a higher $W$. Cost comparisons must match outcomes and scope.

#### Choose a mechanism for the failure

A generative model trained on past examples can create language without evidence about a current obligation. Retrieval supplies applicable artifacts at inference. A deterministic calculation can establish amounts or thresholds subject to valid data and definitions. Prompt changes influence how a model uses context. Constrained outputs can enforce a typed format, while an authority check decides if the typed data permit an action. Fine-tuning needs representative examples, rights, validation against held-out cases, and ongoing cost. It is an alternative investment when the tested error is repeated behavior under known evidence. Match the method to whether the failure changes $q$, $\ell_\theta(s)$, conditional action, or service cost. ([Vaswani et al. 2017](#ref-vaswani2017); [Huyen 2024](#ref-huyen2025); [Schluntz and Zhang 2024](#ref-anthropicagents2024); [Data-Masterclass 2026a](#ref-workshop2026))

A routed system records provenance and input constraints, model/provider path, and the total resources consumed on both resolved and unresolved requests. Use high-consequence test cases and compare the user's actual review burden. A useful answer to an unresolved question may be an explicit referral with the relevant evidence.

#### Exercises · [Worked solutions](#solutions-37) {#exercises-37}

**37.1.** With the worked escalation costs, find minimum availability $q$ of further results. Assess a verified deterministic route with $q=.60$ and cost $1.50$ on that eligible class.

**37.2.** In another class the current best rule earns $5$ per case. Conditional on qualified new evidence its optimal possible action gains average $7.10$. Usable coverage is $.80$ with unchanged fallback. If each escalation costs $1.80$ and budgets and service are otherwise fixed, should it be used?

**37.3.** A model produces well-formed dates but uses whichever revision arrived last, including revoked ones. Propose a route change and describe which payoff or feasibility assumption would need new evidence.

### Unstructured Data, Multimodal Evidence, and Knowledge {#ch-knowledge-multimodal}

An invoice estimate lists twelve authorized units. A receipt substantiates eight units delivered. The two quantities concern different facts. An AI system may require both documents, a time match and a permitted audience to support an internal follow-up. Retrieval coverage becomes a probability of joint events.

#### From item recall to usable evidence

Let $A$ be retrieval of a correct and authorized order and $B$ retrieval of the corresponding receipt, both by the deadline. The relevant evidence coverage is $$
q=\Pr(A\cap B)=\Pr(A)\Pr(B\mid A).
$$ Suppose eligible retrieval rates for each alone are $.90$ and $.80$. Without any restriction on their dependence, $q$ lies between $\max(0,.90+.80-1)=.70$ and $.80$. Independence would give $.72$. If joint success produces the reference action information at the same gains under the independence-from-type premise, per-eligible improvement relative to ordinary handling lies between $.70(5.12)=3.584$ and $.80(5.12)=4.096$. The same item success rates leave an annual $5,120$ range at 10,000 uses. Measure joint correctness by case. An unauthorized match is outside scope even if both files are technically available. ([Lewis et al. 2020](#ref-lewis2020); [Huyen 2024](#ref-huyen2025))

Suppose better receipt recognition raises its marginal rate from $.80$ to $.85$. Under independence of the two retrievals, remaining eligible and authorized conditions fixed, the joint increment is $.90(.05)=.045$, worth $2,304$ annually. If the added receipts belong mostly to cases with missing orders, the gain can be close to zero. A test set should hold the intended pair and describe orders that are missing, ambiguous or denied. Measure the overlap of improvements directly.

![Dated evidence follows its source and scope across parsing, retrieval, generation and review.](../Figures/16-evidence-retrieval.png){#fig-retrieval-chain width="93%"}

#### Preserve the extraction claim

Document parsing needs version, page or region, row and header, units, business and observation dates and authorized linkage. An extracted number can be a candidate and a verified line can be reasoned from under a specific workflow. Distinguish an ordered maximum from a recorded receipt quantity when comparing events. Store indexes and their expiration rules under the allowed purpose. Search can combine exact terms or reference codes with dense retrieval for paraphrases, then rerank under the available evidence and rights. A long context still has ordering and coverage limitations. Use trustworthy structured queries for exact arithmetic on supported inputs. A knowledge graph can encode scoped relations and retain which are inferred or verified. ([Robertson and Zaragoza 2009](#ref-robertson2009); [Reimers and Gurevych 2019](#ref-reimers2019); [Liu et al. 2024](#ref-liu2024); [World Wide Web Consortium 2013](#ref-w3cprov); [Data-Masterclass 2026a](#ref-workshop2026))

An authority document in retrieval can give relevant guidance within its scope. The execution policy must independently decide current permissions for recipients and operations. Reviewed documents are evidence under separate controls. Bind the resulting assertions to sources a person can inspect.

#### Exercises · [Worked solutions](#solutions-38) {#exercises-38}

**38.1.** In 100 eligible cases, current retrieval finds the order in 82 and the receipt in 75. Both are present in 63 cases. Compare observed complete coverage with the independence forecast and algebraic bounds.

**38.2.** A better parse preserves the correct headers in 14 extra cases. In nine of them the second required document is already available and valid. For every extra complete case assume a measured resource gain of $8$. The improvement would run at 100 repetitions of the same volume per year and cost $6,000$. Compute expected annual value after cost.

**38.3.** An index contains a current policy, an expired predecessor and a supplier's annotated copy. Design an evidence contract and trial case for a reliable current answer.

### Evaluating Foundation-Model Applications {#ch-foundation-evaluation}

Evaluate a candidate route on the same eligible decisions as a relevant comparator. In a synthetic exercise, verify the state and action consequences independently. In a field study, use valid causal evidence for effects such as avoiding work. The core comparison is the realized policy and its costs, with binding permissions and severe-error checks applied separately.

#### Paired decision value

For a frozen case $i$ with known state, let $a_{Ai},a_{Bi}$ be the actions in the two simulated routes. The before-cost difference in result is $$
d_i=(a_{Bi}-a_{Ai})(V\theta_i-c),\qquad
\widehat{\Delta G}=\frac1n\sum_i d_i.
$$ This formulation uses only decision disagreements. It weights an added useful call by $38$ and an added false call by $-12$ in the reference example. Model-only scores, claim support, and reviewer quality can help diagnose those disagreements. Each test still needs the proper denominator and current evidence. ([Liang et al. 2023](#ref-liang2022); [Ribeiro et al. 2020](#ref-ribeiro2020); [Kohavi, Tang, and Xu 2020](#ref-kohavi2020))

In 200 paired authorized cases, B adds six true calls and 12 false calls. It removes two true calls and two false calls. Other actions coincide. Evidence is valid and scored independently. Sum differences are $6(38)-12(12)-2(38)+2(12)=32$, so $\widehat{\Delta G}=.16$. An extra cost of $.20$ per eligible case makes the point estimate of added net value negative. For independent representative cases the sample variance of $d_i$ is $(13,568-200(.16)^2)/199\simeq68.16$ and standard error about $.584$. An approximate interval for gross incremental value spans $\pm1.14$ around the point estimate. Per-case dependence, repeated use, or a purposely difficult sample requires a corresponding design. A synthetic worked result does not measure live inference. ([Data-Masterclass 2026a](#ref-workshop2026); [National Institute of Standards and Technology 2024](#ref-nistgenai2024))

#### Assure the evidence behind the score

Record tasks, admissible outputs, actual authority, expected sources and consequence of important errors. A collection of accepted answers can include spurious citations or unsupported claims. Score both the evidence chain and actual workflow behavior. For a judge that accepts eight of 40 independently judged unacceptable outputs, empirical false acceptance is 20% within that label. It cannot certify release by itself when the false accepts concern material commitments. Calibrate accepted and rejected outputs separately, check severity and subgroup scopes, and preserve protected trace information under role. ([Zheng et al. 2023](#ref-mtbench2023); [Huyen 2024](#ref-huyen2025))

A controlled prompt trial changes one condition while fixing eligible case and evidence states. Challenge normal and adverse scenarios and test enforceable policy controls deterministically. Record latency, verification, repeated calls, actionable use and outcomes. Compare the staffing and expenditure actually feasible under the route rather than count every response as useful work.

#### Exercises · [Worked solutions](#solutions-39) {#exercises-39}

**39.1.** In a paired sample of 300, B adds 12 correct calls and 10 false calls, and removes four correct calls and five false calls. Use the benchmark payoffs to find the point estimate of $\Delta G$. What is the largest added cost per eligible case that this estimate covers?

**39.2.** A judge rejects five of 100 acceptable outputs and passes six of 30 unacceptable outputs. Compute both errors and precision among its passes. State why performance in a different range of cases may change pass precision.

**39.3.** A product candidate changes parsing, prompts and provider at once. Design a release study that can isolate at least one mechanism and test an independent workflow limit.

### Governed Agentic Systems and Organizational Knowledge {#ch-agentic-systems}

A lead can assemble evidence from an authorized order product. A reviewer can commission a specialist with a different legitimate role to check prior correspondence. Multi-agent design is a delegation decision over $\Gamma$. It changes the chance that usable evidence reaches a meaningful action, the resources used to verify it and who can receive the result.

#### The specialist threshold

Let $N_A$ be a class of ambiguous eligible cases fixed before the comparison. The lead-only route has coverage $q_L$. A lead-plus-specialist route has $q_S$ with unchanged conditional $G_{\rm good}$ and fallback $G_0$. Under type-independent coverage in this class, added value is $$
N_A(q_S-q_L)(G_{\rm good}-G_0)-K_S .
$$ Here $K_S$ is the additional real capacity for tools, checking, load and correction. A specialist delegated only to gather approved evidence can improve the quality of the recommendation while a distinct person holds the authority to act. If evidence cannot be released back to the lead for this purpose, the return cannot count toward $q_S$. ([Albada 2025](#ref-albada2025); [Data-Masterclass 2026b](#ref-sovereignos2026), [2026a](#ref-workshop2026))

Take $N_A=2,000$, $q_L=.30,q_S=.75$, and a class validated to have the benchmark gain $5.12$ on a usable case. Improvement contributes $4,608$. Added real cost is $3,800$ including $2,000$ of labor. Incremental surplus is $808$. If this labor is freely chosen by a human specialist and an independent quality test distinguishes high and low effort with probabilities $.70$ and $.30$, the minimum contingent bonus in the simplified chapter-12 contract with no private benefit is $2,000/.40=5,000$. Expected spending is $3,500$. The buyer needs a compatible cash budget and the effort has to be induced before treating $.75$ as attainable. The $2,000$ real cost already appears in $K_S$, so adding both the effort and the gross internal bonus to the same consolidated account would double count. ([Tirole 2006](#ref-tirole2006); [Holmström and Milgrom 1991](#ref-holmstrommilgrom1991))

#### Knowledge, roles and verification

Organization memory has dated process knowledge, sources, roles and verified or tentative facts. A saved artifact about usual supplier practice can be helpful evidence of a past event. Current authority for a new outcome is evaluated separately. An autonomous route can choose which allowed source to request, while a fixed workflow takes steps whose order was set in advance. Use the actual workflow to locate whether a tool or model dispatch, read or release is permitted. Model routing and tool/effect routing need separate controls. An independent specialist may have authorized source access that the lead lacks, and the controlled publication back to the lead has a separate grant. ([Schluntz and Zhang 2024](#ref-anthropicagents2024); [Model Context Protocol 2025](#ref-mcp2025); [National Cybersecurity Center of Excellence 2026](#ref-nistagentid2026); [Data-Masterclass 2026b](#ref-sovereignos2026))

The course compares a specific draft with supplier and receipt evidence. It requires a human to approve the exact artifact for inclusion in an internal recommendation. A changed recipient, text or purpose can require a different authority. Estimate comparison costs on the exact permitted task. Unmeasured downstream delivery or settlement has no place as a proven benefit of a draft-only route. ([Data-Masterclass 2026a](#ref-workshop2026))

#### Exercises · [Worked solutions](#solutions-40) {#exercises-40}

**40.1.** If the same specialist is available to only 1,000 cases in the predefined class, calculate maximum annual incremental cost for that class at the original coverage change. Explain why selected routing needs new conditional evidence.

**40.2.** At the original class size, supervision costs a further $900$. Find the break-even coverage of the specialist route with the original lead-only coverage.

**40.3.** A specialist can see older correspondence and may return an approved finding on an active request. The lead can prepare a draft. Specify the set of authorities for retrieval, return, internal inclusion and an actual external send.

### Durable Agent Execution and Operational Control {#ch-agent-execution}

An agent proposes an internal review item. A human gives limited approval and the system requests a destination action. If the destination accepts but its response is lost, the workflow may believe the action is pending. The recommended choice and the actual effect belong to different variables. In the baseline $a=1$ counts one completed authorized effect. An extra duplicate may add cost and no repeatable benefit.

#### From intent to outcome

Let $M$ be the number of copies of an intended effect that are actually accepted for a proposed action. Assume effects are in scope, the benefit accrues at most once, ordinary handling is the fallback, and each accepted effect incurs $c$. Let $L_R$ denote additional harm per duplicate, such as cross-team correction. The effect payoff is $$
V\theta\,\mathbf 1\{M\ge1\}-cM-L_R(M-1)^+ .
$$ At $M\in\{0,1\}$ this reduces to the common model with $a=M$. An uncertain acknowledgment changes what the worker knows about $M$. A fresh key requests a new intent and can increase $M$. A durable reconciliation checks the exact authorized object, records the destination receipt, and repeats only a safe and still authorized request under the same identity when reliable rules permit. If the effect remains unresolved, defer to the appropriate authority. ([OpenDataFabric Project 2026](#ref-odf2026); [LangChain, n.d.](#ref-langgraphdurable); [Data-Masterclass 2026a](#ref-workshop2026))

#### Price a reliable recovery path

Take 10,000 eligible cases and 2,400 accepted positive-case intents under the benchmark. In 5% of the submitted intents the acknowledgment is ambiguous. In a hypothetical comparison, suppose a weak path creates another effect in $.60$ of these cases and a governed journal path in $.01$, with equivalent first completions and no more than one extra effect. If a duplicate uses $c=12$ and another $L_R=30$ of real resources, the expected saving is $$
2,400(.05)(.60-.01)(42)=2,973.60 .
$$ Extra journal and recovery cost of $2,200$ and independently estimated delay loss of $500$ give net improvement $273.60$. A policy barring duplicate sensitive effects is a separate constraint. The example explains the economic benefit of removing a failure pathway even where the comparison route would be rejected on other grounds.

![The prepared intent, approval and accepted outcome are distinct, with reconciliation after ambiguous acknowledgment.](../Figures/17-agent-execution.png){#fig-intent-sequence width="93%"}

#### Scope of replay

A checkpoint needs task and node state, evidence versions, current grant requirement, immutable intent and action identity. A receipt is evidence given by the destination. Retrying computation after a lost response and executing a new business event are separable. Access at resumption can expire. Validate approver, exact artifact, audience, parameters and time of current use. Budgets for calls, resources and delay can set a lawful stop. Trace identifiers and durable outcomes without retaining unnecessarily sensitive payloads. ([Data-Masterclass 2026b](#ref-sovereignos2026); [OpenTelemetry, n.d.](#ref-opentelemetry))

The offline exercise in [Appendix C](#app-model-lab) uses a local review queue, a worker checkpoint and fixed synthetic inputs. It demonstrates the difference between confirmed state and an unresolvable request. It can supply operating evidence for the fixture and no forecast of how an external model would reason on live cases.

#### Exercises · [Worked solutions](#solutions-41) {#exercises-41}

**41.1.** With the original costs and rates, find the minimum ambiguous-acknowledgment probability that justifies the governed route on expected resource value.

**41.2.** A supervisor approves inclusion of a reviewed draft in a recommendation. During a restart a new draft and a different audience appear. Give the relevant state transitions and classify a timeout on the old approved intent.

**41.3.** Suppose a stricter controller prevents the last $.01$ of duplicate probability conditional on ambiguity. It loses 20 unique effects, each with expected net gain $20$. Is it better at the supplied payoff? State an independent condition for adopting it.

### Assurance for Automated Decisions {#ch-ai-assurance}

A candidate action passes a score threshold and proceeds if a person approves it. Human oversight can remove mistakes and introduce false stops, delay and expense. Its value depends on how the person can see the evidence, what action rights they have and which cases receive limited review time.

#### Review only where it can change a decision

Among proposed calls group $j$ has true state probability $p_j$. Before review the expected per-proposal value is $Vp_j-c$. Assume the reviewer stops a fraction $h_0$ of calls on type zero and $h_1$ of calls on type one, and review costs $k_R$. Conditional on the proposal and named group, value of review relative to making the call immediately is $$
(1-p_j)c h_0-p_j(V-c)h_1-k_R .
$$ The first term avoids unnecessary effort. The second loses valuable calls. A reversible task and an adverse high-impact action can have different allowed alternatives and consequences. The model treats review of a proposal with no recommendation change as pure cost, unless it supplies separately required assurance or later value.

With $h_0=.50,h_1=.05,k_R=2$ and the usual $V,c$, review adds $1.63$ per case at $p_j=.30$. At $p_j=.60$, it reduces modeled value by $.74$. Higher $p_j$ up to these values leaves fewer false calls to prevent and more useful ones to stop. If paid reviewers can improve $h_0$ or reduce $h_1$ with costly learning, test actual safeguards and model incentives. For a common review budget apply the per-slot comparison under admissible duties, like [Chapter 3](#ch-uncertainty). Some consequences require review independently of this dollar comparison. ([Tabassi 2023](#ref-nistai2023); [Amershi et al. 2019](#ref-amershi2019))

#### Test independence of judgment and the actual remedy

Evaluate assisted and ordinary human conditions with comparable workload and an appropriate design. Observe wrong deference, useful overrides, time, final action and access to correction. A reviewer's agreement with an automated proposal can reflect common mistaken evidence. A reason recorded before displaying the suggestion can help test one form of overreliance. A nominal approved-by field is inconclusive unless staff have resources, evidence and power to intervene. Empirical evidence on human--AI work shows why the comparator and specific task matter. ([Bansal et al. 2021](#ref-bansal2021); [Buçinca, Malaya, and Gajos 2021](#ref-bucinca2021); [Vaccaro, Almaatouq, and Malone 2024](#ref-vaccaro2024))

Register intended purpose, actors, current legal and policy scopes, artifacts, tests and scope for independent challenge. A service assistant and a decision that affects access or pricing can have different validation and applicable obligations. Review the current rules for the actual role and use. Preserve a lawful channel for affected people to challenge data and merits, to stop a defective route, correct decisions and reevaluate results after a material change to model, evidence or authority. ([European Union 2024](#ref-euai2024), [2026](#ref-euaiomnibus2026); [European Insurance and Occupational Pensions Authority 2025](#ref-eiopa2025))

#### Exercises · [Worked solutions](#solutions-42) {#exercises-42}

**42.1.** For the worked review rule find the maximum $p_j$ at which discretionary review pays before shared fixed cost. Verify the inequality.

**42.2.** In 1,000 proposed operations, 300 have $p_j=.30$ and 700 have $.60$. If 200 slots are available, allocate replacements and compute additional value. Compare with using all slots uniformly by random proposal.

**42.3.** A supplier updates the model while keeping its name. State a valid partial service, a scope for independent revalidation and evidence that a person can effectively correct a previous affected case.

## Part VII · Applications and Sector Institutions

Change the asset, the mandate, and the constraint while keeping the decision account visible.

### Applications in Insurance {#ch-insurance}

An insurer can use data to select prevention, estimate future obligations or change what policyholders pay. The decision account counts resources and participation separately so a reduction in reported indemnity does not masquerade as prevented harm.

#### Classification as transfer and prevention as action

Take equal groups with loss probabilities $.15$ and $.05$ and loss $1,200$. Their expected claim costs are $180$ and $60$. With a common fair-in-expectation premium of $120$, the first group receives $60$ in expected net financing from the pool and the other provides it. If insured participation, behavior and expenses all remain fixed, moving from this common price to group-specific premiums changes financing by $\pm60$ and leaves expected physical losses at $120$ per participant. It can affect the value of ex ante pooling when type is unresolved. When prices change enrollment, composition and protection are additional equilibrium questions. ([Weinert 2026](#ref-weinertinsurance2026); [Hirshleifer 1971](#ref-hirshleifer1971))

Now an optional intervention avoids $V=24$ of real repair cost for type $\theta=1$, at cost $c=10$. Use conditional benefit probabilities $.65$ and $.25$ in the two groups. Their per-intervention net values are $5.60$ and $-4.00$. If the groups remain equal and no group indication is available, a universal policy earns $.80$ per enrolled person and is better than no offer with these assumptions. With an authorized group observation, the informed rule offers only to the first group, earning $.5(5.60)=2.80$ per enrolled person. That observation thus raises real resources by $2.00$ per enrollee over the actual universal policy before evidence cost. Financing can preserve the common premium while the prevention design changes, subject to the actual law and applicable mandate.

#### Historical accounts and a different time horizon

A simplified reserve movement is $$
R_{\rm close}=R_{\rm open}+\text{new estimates}+\text{revisions}-\text{paid}.
$$ With $1.20$ million opening, $.42$ million new, $.05$ million revised up and $.39$ million paid, close is $1.28$ million. Paid plus change in outstanding is $.47$ million in this simplified account. Lower cash can coexist with higher outstanding liability. A service trial must distinguish actual prevented repair, avoidable staff work, timing and legitimate customer entitlement. It also checks changes in inputs and follow-up that hide costs. ([Weinert 2026](#ref-weinertinsurance2026); [European Insurance and Occupational Pensions Authority 2025](#ref-eiopa2025))

Actuarial development uses cohorts at comparable maturities and declared cutoffs. The benefit classification for a service decision is a separate authorized use. Document which data products supply relevant histories, which roles decide on disclosure and whose resources are improved. Actual pricing and claims operations involve institution-specific duties.

#### Exercises · [Worked solutions](#solutions-43) {#exercises-43}

**43.1.** With the prevention values above and equal groups, drop the benefit probability in the first group to $.55$. Compute universal and targeted policy values and the gross value of the group observation over the best uninformed action.

**43.2.** At the original prevention values, a data supplier charges $1.60$ per eligible enrollee and a fixed $6,000$ per year. Find break-even enrolled volume against the universal policy.

**43.3.** A new call service reduces cash claims paid during a reporting quarter while verified outstanding estimates rise. Explain which decision quantities are needed to distinguish improved real service from a timing or transfer effect.

### Applications in Industry and Retail {#ch-industry-retail}

A warehouse chooses stock before uncertain demand. An additional unit helps if demand otherwise exhausts what it holds. This is the same decision threshold in an industry setting.

#### Derive the ordering rule from an incremental action

Let $D$ be integer demand and $Q$ current planned quantity. The extra action $a=1$ increases stock to $Q+1$. An avoided shortage is worth $C_u$ and an extra leftover costs $C_o$. Let $\theta=\mathbf1\{D>Q\}$. Relative to $Q$, the incremental value is $$
C_u\theta-C_o(1-\theta)=(C_u+C_o)\theta-C_o.
$$ Thus $V=C_u+C_o$, $c=C_o$, and taking one more unit is justified when $\Pr(D>Q)>C_o/(C_u+C_o)$ given the known conditions. For linear costs and nonnegative quantity, the marginal gain decreases with $Q$. An optimal integer order is the smallest $Q$ for which $\Pr(D\le Q)\ge C_u/(C_u+C_o)$, with ties allowing adjacent optima where probabilities make the marginal change zero. ([Arrow, Harris, and Marschak 1951](#ref-arrow1951))

For probabilities $.15,.30,.35,.20$ at demands $0,1,2,3$ and $C_u=40,C_o=15$, the cumulative values are $.15,.45,.80,1$. Target is $40/55\simeq.7273$, so $Q=2$. Expected cost at two is $15[2(.15)+.30]+40(.20)=17$. At three, cost is $15[3(.15)+2(.30)+.35]=21$. A supply limit, substitution or shared capacity changes the set of allowable increments. A projected stock record also needs timing and units compatible with the real beginning inventory.

#### Evidence when sales are censored

Under lost sales and availability $Q$, observed sales are $\min(D,Q)$. A sale count of $Q$ establishes $D\ge Q$. It does not distinguish demand $Q$ from a shortage. The $p_s$ relevant to the next unit can be severely understated if a product records sales alone as demand. A trial can vary inventory in carefully scoped stores, examine unserved requests and test through comparable lead times. Forecasting only on fully served periods can select narrow conditions. Compare with simple forecasts at actual origin and horizon, count lead-time demand and review service by location. ([Hyndman and Athanasopoulos 2021](#ref-hyndman2021))

Retail, supplier and inventory systems observe different events. Batching or strategic procurement can amplify order variation relative to point demand. With demand values 98, 102, 98, 102 and orders 80, 120, 80, 120, the variance ratio under a common denominator is $400/4=100$ despite equal total orders and demand. Governed exchange can improve useful evidence, and price, order-size and supplier terms still affect actual incentives. ([H. L. Lee, Padmanabhan, and Whang 1997](#ref-bullwhip1997))

#### Exercises · [Worked solutions](#solutions-44) {#exercises-44}

**44.1.** In the same demand table set $C_u=35,C_o=55$. Find $Q$ and its expected cost. Compare with $Q=2$.

**44.2.** In 3,000 eligible replenishments the prior is $\Pr(D>Q)=.25$. An experiment is usable for $.70$ independently of state and the result. Among usable signals the positive fraction is $.40$, with posteriors $.40$ and $.15$ on positives and negatives. At $C_u=40,C_o=15$, compute the incremental gain of ordering an extra unit on a positive. What annual evidence cost can the experiment support when missing results use the prior?

**44.3.** A site only records sales on days where its system was open. Give evidence requirements for learning the lead-time distribution and interpreting the resulting $p_s$.

### Applications in Banking and Financial Operations {#ch-banking}

A treasury desk decides whether to reserve emergency funding before a settlement window. A previous report says there is enough cash. The current effective balance, eligible holds and confirmed payments alter that inference. Use ordinary funding as $a=0$ and an incremental line reservation as $a=1$.

#### Reconcile the information before computing the payoff

In millions, opening balance is 2.00, accepted credits .45 and accepted debits .38. True booked close is 2.07. An extract omits a valid .04 debit and shows 2.11. An active unposted .12 hold makes actual available balance 1.95 under this example's rule. The observed extract therefore overstates available resources by .16 million when used for today's liquidity. Signed reporting and an actual booking decision need cutoffs, classification and authorization appropriate to each. Reconcile booked, pending, reversed and cancelled status against independent confirmations. ([Basel Committee on Banking Supervision 2013](#ref-bcbs239), [2026](#ref-bcbs239followup2026))

Let $\theta=1$ indicate that a line reservation prevents a timing loss, and let $V=40,000$ and $c=8,000$. Absent further evidence suppose $p=.30$. Then ordering the reservation yields $pV-c=4,000$ and is preferred if lawful and available. A current authorized ledger and clearing observation gives two equal-sized classes, with posteriors $.10$ and $.50$. The comparison is $$
G_{\rm good}=\tfrac12[.10V-c]^++\tfrac12[.50V-c]^+=6{,}000,\qquad
G_0=[.30V-c]^+=4{,}000 .
$$ Reserve only in the second observed class. Usable evidence can support up to $2,000$ per eligible window at full quality, before new fixed expenses and time loss. The gain depends on which funding action changes following the report.

#### Timing, close and model risk

An accurate feed can still arrive after the reserve window. Test days with high loss dependence, current permissions and reconciliation at the cutoff. Supervisory and internal obligations for risk data, governance and model validation depend on actual role, jurisdiction and contractual obligations. A live risk signal and a signed report can use a common product with distinct acceptance. The cited banking guidance gives a framework for proportionate model risk work in scope. Generative or agentic systems and external tool rights require applicable governance for their actual use. ([Basel Committee on Banking Supervision 2013](#ref-bcbs239); [Board of Governors of the Federal Reserve System 2026](#ref-fedsr262026); [Board of Governors of the Federal Reserve System, Federal Deposit Insurance Corporation, and Office of the Comptroller of the Currency 2026](#ref-fedsr26scope2026))

#### Exercises · [Worked solutions](#solutions-45) {#exercises-45}

**45.1.** Using the worked reserve comparison, determine $W$ per window relative to ordinary funding already optimized on $p=.30$ if current evidence is usable with probability $.75$ and its per-window resources cost $1,100$.

**45.2.** Keeping the two-posteriors situation, raise reservation cost to $12,000$. Compare best uninformed and informed decision values at $q=1$. Explain what changes in the uninformed choice.

**45.3.** A daily regulator-facing report and an intraday funding application both use the same reported balance. Define evidence and a cutoff test that would justify different treatments of a pending payment.

### Applications in Digital Products and Customer Journeys {#ch-digital-products}

A product team offers a message or other feature to eligible accounts. A measurement system can observe exposures and conversions. The economic state is whether the assigned offer changes a valued outcome, given timing, costs and competing alternatives.

#### Incremental purchase rather than attributed activity

Let $Y(1),Y(0)$ record a purchase within the accepted horizon under offer and comparison. When each marginal purchase has contribution $L$ after routine costs and an offer uses $c$, the decision gain is $$
v(s)=L\,\mathbb E[Y(1)-Y(0)\mid s]-c
$$ for valid conditions and eligibility. If there are only affected and unaffected types and no reduction in purchase under the offer, $\Pr(\theta=1\mid s)$ is the incremental purchase rate at that scope. General effects can run in either direction. A high estimated purchase propensity alone is not the expected effect of the offer. ([Gordon et al. 2019](#ref-gordon2019); [Kohavi, Tang, and Xu 2020](#ref-kohavi2020))

A randomized campaign assigns 10,000 accounts to each condition. There are 520 and 470 accepted purchases. At $L=30$ the point estimate of gross contribution for 10,000 offers is $50(30)=1,500$. Campaign costs $2,000$, so the point estimate is $W=-500$. Giving the campaign credit for all treated purchases would equate exposure with incremental contribution. This comparison needs maintained eligibility, pricing, assignment evidence, and treatment of uncertainty and interference.

#### A justified targeted policy

Suppose a separate trial finds conditional effects of $.010$ and zero for two equal groups, with $c=.20$ per assigned account. Group gains are $.10$ and $-.20$. A universal offer earns $-.05$ per eligible account. A matched targeted offer earns $.05$ before separate cost of obtaining group evidence, because it serves half of the population. At 10,000 eligible accounts this is $500$ relative to ordinary handling. Record the effect region and costs, and test that the segmentation and access are authorized. Uptake, defensive guardrails and support effort can change with targeted deployment. Policy discovery based on repeated testing needs a held-out evaluation and an accountable decision to stop.

#### Cohorts, denominators, and service

An event in an app can represent an attempt while an approved order system establishes actual purchase. Silent changes to logging can manufacture a conversion gain. Define the unit and horizon, group membership and channel change, and verify accessible routes. A cohort of 1,000 people may include 600 with monthly renewal eligibility and 360 actual renewals, a 60% rate for the known eligible class. Define what evidence is missing in other cohorts before comparing historical retention. Guardrails can include error, access failure and customer burden even where purchase lift appears positive. ([World Wide Web Consortium 2024b](#ref-w3cwcag22); [Kohavi, Tang, and Xu 2020](#ref-kohavi2020))

#### Exercises · [Worked solutions](#solutions-46) {#exercises-46}

**46.1.** Two comparable randomized groups of 4,000 have 184 and 156 confirmed purchases. At $L=25$ and $900$ cost of assignment to the offer, compute $W$ and break-even contribution.

**46.2.** In the target example the responsive group is only 30% of eligible cases. At the same estimated effects and $c=.20$, find the value of correct targeting per eligible case and state the maximum separate evidence cost per eligible case.

**46.3.** A change raises observed web completion and increases waiting in an assisted channel. Define the scope and actual effects needed for an organizational investment conclusion.

### Applications in Public Services {#ch-public-services}

A public office has limited slots for additional application support. The gain from reaching somebody can include avoided repeat visits and obtaining a timely decision under applicable rights. The current count of users who received a service omits eligible people who could not enter it.

#### An eligible denominator is part of the decision

Suppose an independently assessed population includes 1,000 potentially eligible people. Of 700 recorded eligible applicants, 560 receive timely decisions. The rate among known eligible applicants is $.80$. The estimated population rate is $.56$ if the numerator covers all eligible timely decisions. If another office has fewer online failures and serves more difficult new applicants, its applicant rate can fall while reaching more eligible people. Use a matched population, a suitable follow-up and a public account of who may have been excluded. ([Hallsworth et al. 2015](#ref-hallsworth2015); [European Union 2016](#ref-eugdpr); [World Wide Web Consortium 2024b](#ref-w3cwcag22))

Let $j$ distinguish web and assisted cases for which independent causal evidence estimates reductions $.05$ and $.15$ in repeat requests from an extra appointment. With $L=100$ as a stated resource and service valuation and $c=3$ per delivery, gains are $2$ and $12$ per appointment. Ordinary access is offered to all in this experiment. There are 1,000 optional slots and at least 1,000 eligible cases in each channel. With $n_W,n_A$ the web and assisted slot allocations, the resource objective is $$
\max_{n_W,n_A\ge0}\ 2n_W+12n_A
\quad\text{subject to}\quad n_W+n_A\le1{,}000 .
$$ The resource-maximizing rule offers assisted appointments only. If the applicable service rule adds $n_W\ge300$, choose 300 web and 700 assisted, giving $9,000$ before other costs. The unconstrained $12,000$ comparison reveals an opportunity cost of $3,000$ under the model. A separate service objective or distributional assessment determines what to require. There is no monetary inference from the floor alone.

#### A public objective and an action set

If a legitimate decision rule assigns welfare weights $\omega_j$ to specific benefits, use those explicitly. A shared capacity problem can maximize $\sum_i a_i[\omega_{j(i)}V_i p_i-c_i]$ over options meeting access floors and institutional rights. This example applies weights to benefits only. A different public assessment may weight resource costs or impose nonmonetary prohibitions. Records, affordability and recourse constrain the resulting action set. An open aggregate product can support independently legitimate analysis subject to safe release, retained definitions and a correction route. ([European Union 2019](#ref-euopendata2019); [World Wide Web Consortium 2024a](#ref-w3cdcat))

A controlled rollout can retain ordinary channels and compare accessible eligible populations under changing demand. Measure actual admissions, decisions and appeals by field office, include channels outside the portal, and study cluster spillovers. The value of coordination across agencies depends on compatible authority and timing. A transfer of administration cost appears in the resource ledger at the destination.

#### Exercises · [Worked solutions](#solutions-47) {#exercises-47}

**47.1.** With the worked figures and 800 available slots, reserve at least 240 for web. Find the optimal division and the payoff difference from the unconstrained choice.

**47.2.** A verified estimate finds 1,600 potentially eligible people. One thousand recorded eligible individuals apply and 760 receive timely decisions. Calculate both rates and describe a possible limit of each.

**47.3.** A data-linkage programme shares first contact times across two offices. Design an outcome and recourse path that could detect a hidden denial of timely support.

### Applications in Healthcare Operations {#ch-healthcare}

A health operations team can add a shift in case a service window is overloaded. This is a scheduling decision. Clinical priorities and the right to particular care are separate inputs determined by appropriate authorities.

#### A useful forecast moves staffing

Demand $D$ is 20 on ordinary days and 40 on high days, with $p=.40$ high. Current capacity is 24, and an extra shift raises it to 36. If unmet demand costs $90$ per appointment, avoided cost is $$
90\big[(D-24)^+-(D-36)^+\big]
=1{,}080\,\mathbf 1\{D=40\}.
$$ The shift costs $250$. The common action rule staffs when $p_s>250/1,080$. With no forecast the best policy adds a shift, earning $.40(1,080)-250=182$ per day. At high demand even the extra shift leaves a shortfall of four. A hard requirement to cover all necessary demand would require a feasible option beyond this pair.

Use forecast sensitivity $.80$ and false-positive fraction $.10$. True and false positive masses are $.32,.06$. Total unconditional positive contribution is $.32(830)-.06(250)=250.60$. A negative forecast has contribution $.08(830)-.54(250)=-68.60$. Then the gross improvement from acting on the qualified forecast over the already optimal basic plan is $68.60$ per day, with equal legitimate outcomes and staffing available. If the forecast is unavailable or late, continuing the already planned shift protects the $G_0$ comparison. Reducing the number of shifts under this design needs evidence that shortfall safeguards remain satisfied. ([Hyndman and Athanasopoulos 2021](#ref-hyndman2021); [Damschroder et al. 2022](#ref-damschroder2022))

#### Scope of the evidence

Observed appointments may omit people unable to book. "Attended" and "referred" are different events from different services, and financial spending is an imperfect proxy for need. Keep identity, provenance, period, services and predictions separate. A governed interoperability pathway can communicate records and their derivation. It needs separate authority for provision, scheduling analysis and applicable secondary use. Cross-site validation should compare whether actions remain timely and feasible and where they displace ordinary work. Review who can contest or reinterpret a record. ([Health Level Seven International 2023](#ref-hl7fhirr5); [European Union 2025](#ref-euehds); [Obermeyer et al. 2019](#ref-obermeyer2019))

#### Exercises · [Worked solutions](#solutions-48) {#exercises-48}

**48.1.** If the shift instead costs $380$, compute best uninformed value and best forecast value under the same evidence probabilities.

**48.2.** At the original $250$ shift cost, when only $.75$ of forecasts are timely and the old uninformed policy remains the fallback, how much can the team pay per eligible day at break-even?

**48.3.** A shift increases total throughput but priority patients wait longer. Give an institutional constraint and scoped outcome comparison within which the capacity calculation may be used.

### Applications in Workforce Analytics {#ch-workforce}

A service team uses an assistant to prepare case work. Its performance metrics also inform evaluation and advancement. A new measurement changes worker incentives and how saved capacity is used. Both can change the model inputs the organization thought it was observing.

#### Effort can substitute across tasks

Let a worker have time for either additional visible completions or verification of difficult records. Choose $e=1$ for verification at private opportunity cost $d_i$ and $e=0$ for visible work. Let the independent pass probability for valid evidence rise from $.40$ to $.75$ under verification. If the job currently rewards visible completions, that foregone award belongs in $d_i$ as a private cost when the worker considers switching. A bonus $b_i$ on independent pass can implement effort for the maintained alternatives if $$
(.75-.40)b_i\ge d_i-[B_i(1)-B_i(0)] .
$$ With $d_i=70$ dollars in the observation period and no direct local benefit, the minimum is $200$, expected pay $150$ on pass. The organization compares increase in true $W$ with real cost and tests whether measured activity has been displaced elsewhere. A purely financial portion of the opportunity cost is a transfer within the chosen scope. It must remain in the employee's utility even when excluded from consolidated real costs. ([Holmström and Milgrom 1991](#ref-holmstrommilgrom1991); [Lazear 2000](#ref-lazear2000))

#### Distinct staffing constraints

An assistant frees two minutes in 1,200 of 2,000 front-line cases today. It adds four specialist minutes in 100 cases. At defensible marginal opportunity values $.50$ and $.75$ per minute, the resource effects are $1,200$ freed and $300$ used. If the assistant costs $200$, the net resource gain is $700$ before other consequences. Specialist slack is only 200 minutes. Then the modeled full-scale policy is infeasible without new review capacity or changed scope. If eligible cases can scale uniformly without new fixed cost and additional resource terms are proportional, reduce volume by half to meet specialist availability. Front-line time only becomes valuable when the organization can use it for meaningful work or genuine cost reduction. The example uses explicit opportunity values and assumes actual productive reuse.

Evidence from a service workplace can support claims about its particular treatment, population and outcomes. Compare held-out tasks, effects on rework, novice and experienced staff, capacity of the reviewer, and work omitted by the metric. A promotion decision needs its own approved relevant evidence, employee safeguards, ability to challenge and coverage of comparable opportunity. Data produced while helping somebody need a valid authority before any distinct assessment use. ([Brynjolfsson, Li, and Raymond 2025](#ref-brynjolfssonwork2025); [Noy and Zhang 2023](#ref-noyzhang2023); [European Union 2024](#ref-euai2024), [2016](#ref-eugdpr))

#### Exercises · [Worked solutions](#solutions-49) {#exercises-49}

**49.1.** In the motivating effort model, the employee personally benefits by $21$ from verified practice. Find the minimum bonus and expected bonus. What additional information is needed to calculate firm-wide surplus?

**49.2.** In the assistant example, marginal specialist cost is now $1.10$ per minute, and the supplier fee is fixed at $200$ per day. If only half the cases are admitted because of capacity, compute net marginal daily value under the proportional workload premise.

**49.3.** The product metrics improve in a pilot while senior reviewers report more interruptions. Give a valid design and two different stakeholders' payoff terms that would clarify the change.

### Applications in Energy and Climate Adaptation {#ch-energy-climate}

A network can buy flexible capacity or reinforce local infrastructure. Severity has more than two states and effects cross institutional boundaries. Define net payoff of a policy in each scenario relative to ordinary operation. The same marginal choice applies with the full distribution and explicitly binding service constraints.

#### Expected cost, regret and credible adverse states

Let $j$ index scenario with cost $C_{aj}$ for action $a$. When all stated costs include the necessary resources and there is no advance scenario signal, the common account evaluates plan $a$ relative to ordinary operation as $$
W(a)=\sum_j \omega_j(C_{0j}-C_{aj}),\qquad \sum_j\omega_j=1 ,
$$ with weights describing the stated scope. A binding limit may require $C_{aj}\le\bar C$ in all credible scenarios, independent of weights. A comparison can instead minimize maximum regret relative to that scenario's feasible statewise reference best. This generalizes the economic models in [Chapter 3](#ch-uncertainty). ([Intergovernmental Panel on Climate Change 2022](#ref-ipcc2022); [Boyd and Vandenberghe 2004](#ref-boyd2004))

| Plan, in thousands   | Modest | High | Extreme |
|----------------------|-------:|-----:|--------:|
| Ordinary arrangement |     80 |  210 |     450 |
| Flexible capacity    |    130 |  180 |     310 |
| Reinforcement        |    200 |  210 |     240 |

At weights $.60,.30,.10$, costs are 156, 163 and 207. With no other valuation or constraint, use the ordinary arrangement. A ceiling of 320 eliminates it and selects flexible capacity on expected cost. Scenario bests over the full candidate set are 80, 180 and 240. Worst regrets measured against those bests are 210, 70 and 120, respectively. If the scenario-best reference must satisfy the same all-scenario limit, compute those benchmarks over the reduced feasible set rather than mixing them. These calculations are not a forecast of extreme outcomes. Specify whose losses and operations the numbers include.

![The cost ceiling can remove an alternative whose expected cost is lower at the assumed scenario weights.](../Figures/22-climate.png){#fig-scenario-choice width="93%"}

#### Physical measures and usable observations

If average generation in four quarter-hours is 90, 92, 83 and 87 MW, energy is $.25(90+92+83+87)=88$ MWh. Replacing the third reading by zero yields $67.25$ MWh. Where the decision time permits, obtain a valid reading or report an approved partial value with uncertainty. A geospatial decision similarly needs the correct footprint, coordinate system, and valid and observation dates. A flood extent measures hazard. Asset exposure, vulnerability and infrastructure dependencies affect the outcome of an actual intervention. Common formats and provenance can improve usability while changing which authorities have meaningful access. ([European Network of Transmission System Operators for Electricity n.d.](#ref-entsoe); [Open Geospatial Consortium 2025](#ref-ogcstac); [Intergovernmental Panel on Climate Change 2022](#ref-ipcc2022))

#### Exercises · [Worked solutions](#solutions-50) {#exercises-50}

**50.1.** Recalculate expected costs at weights $.45,.35,.20$ and impose a maximum scenario cost of 300. State the best option before and after the constraint.

**50.2.** Recompute the maximum regrets for the two feasible plans under the 320 ceiling when the scenario-best benchmarks are restricted to those two plans. Compare with the worst-regret choice under the full reference set.

**50.3.** A 15-minute observation of 110 MW is missing and a consumer reports zero. The other interval means are 100, 90 and 80 MW. Compute understatement if 110 is verified later. Give evidence roles for operational and historical uses.

## Part VIII · Migration, Transformation, and the Capstone

Compare feasible designs over time and reopen the investment with combined evidence.

### Migration, Versioning, and Responsible Retirement {#ch-migration}

A successor uses a new evidence definition. An institution has to decide when to give it authority, what service remains with the incumbent and how to retire the old path. The alternatives differ in present evidence, time to learn and the reversibility of actions.

#### Price learning during parallel work

Let $T$ be weeks of parallel testing, with direct real cost $k_P$ per week and foregone operating gain $b$ per week while the successor remains in shadow. Suppose the test and correction reduce the probability of a resolvable important defect from $p_D$ to $p_D'$, with consequence $L_D$. Relative to immediate lawful switch, under common discounting over the short comparison, value of the added interval is $$
(p_D-p_D')L_D-T(k_P+b).
$$ A test has this value only if its evidence changes action and the anticipated correction is feasible. A positive expected dollar value cannot resolve a prohibited effect. Set rights and service restrictions before comparing. If a valid pilot reduces uncertainty about the sign of the whole investment, use the staged option calculation in [Chapter 8](#ch-investment). ([Fowler 2004](#ref-fowlerstrangler); [Howard 1966](#ref-howard1966))

Suppose $k_P=12,000$, $b=3,000$, $T=3$, and verified expected loss reduction is $60,000$. Parallel operation adds $15,000$ of value under these assumptions. If the third week has little new evidence, compare the gain of that extra week with its $15,000$ cost. The value comes from which dependence, permission or record mismatch would be corrected, or from making a justified choice to keep the current path. Accepting any unresolved defect simply because the test is over changes the assumed gain.

#### Preserve one place of effect acceptance

Observe actual dependency, rare reports, partner extracts, archive use, grants and time horizon. Join old and new results at a common cutoff and classify differences as authorized changes, unresolved interpretation or defect. An exercise that replays 10,000 cases can find 9,970 exact matches, 26 authorized corrections, and four prohibited widenings of access. The aggregate match fraction is high and the forbidden state still rules out release at its tested scope. The numbers are coverage evidence for a test, not authority to change the defined tolerance.

A legacy and a successor can calculate side by side without duplicating external effects. Identify a single effect authority at cutover or a proven shared invariant. Preserve accepted, uncertain and canceled outcomes through adoption of the new route. Backup and restore must respect contemporary grants and discontinued schedules. Withdrawal of ordinary access and historical reconstruction have distinct objectives, with recognized obligations and ownership. ([OpenDataFabric Project 2026](#ref-odf2026); [A. Jones 2023](#ref-jonescontracts2023); [National Institute of Standards and Technology 2010](#ref-nistcontingency2010))

#### Exercises · [Worked solutions](#solutions-51) {#exercises-51}

**51.1.** Parallel work costs $7,000$ per week and delays $2,000$ of expected improvement per week. Two weeks reduce defect risk from 20% to 6% and the defect costs $150,000$. Compare with immediate switch. Find the minimum probability improvement required.

**51.2.** In the numerical release comparison, the four widening errors affect 400 protected test cases. Give the overall and protected-class wrong-allow rates and propose a credible acceptance gate.

**51.3.** A payment could have been accepted shortly before a migration. Explain how authority, a stable effect ID and evidence of the original request change the transition.

### Transformation, Evaluation, and the Capstone {#ch-transformation}

The board must choose an operating design after the positive-signal study. The decision now depends on a revised case payoff, availability, information errors, honest domain effort and specialist capacity. This chapter solves a joint comparison using the notation developed so far.

#### Calibrate the original signal at the pilot boundary

The study in [Chapter 6](#ch-causal-evidence) supports a modeled gross benefit of $24$ per positive case in its scope. The engineering benchmark assigned two thirds of positive cases to $\theta=1$. For this teaching extension assume that classification of types remains valid, intra-type payoffs are homogeneous, and adopt $V=36$, since $(2/3)(36)=24$. This is an explicit calibration assumption. The pilot alone identifies an average effect for tested positives and does not identify invariant effects for other score, route and user populations. The calculations below are conditional on follow-up evidence supporting those premises. All eligible ordinary service continues and $c=12,p=.20,N=10,000$.

#### Compare three feasible designs before scarcity

Central service C retains the original likelihoods. Mesh service M employs governed domain products, avoiding some false positives and improving timeliness. An evaluated AI step A plus M detects additional cases of type one without increasing the modeled false-positive probability. The annual data, staffing of products and operating costs $K$ below include verification but exclude the $12$ per actual action already in $g(+)$. Assume all the parameters refer to the same eligibility, purposes and actual comparator. When evidence is unusable, use ordinary handling. No valuable negative-signal action is established in the specified regime.

| Design                 | $\alpha$ | $\beta$ | $q$ | Annual $K$ |
|------------------------|---------:|--------:|----:|-----------:|
| C, central             |      .80 |     .10 | .80 |     20,000 |
| M, domain products     |      .80 |     .08 | .92 |     22,000 |
| A, M with evaluated AI |      .90 |     .08 | .92 |     25,500 |

For each design write $r_+=p\alpha+(1-p)\beta$, $g(+)=p\alpha(V-c)-(1-p)\beta c$, and compute $W=Nqg(+)-K$. C gives $r_+=.24,g(+)=2.88,W=3,040$. M gives $r_+=.224,g(+)=3.072,W=6,262.40$. A gives $r_+=.244,g(+)=3.552,W=7,178.40$. A leads M by $916$ in this calculation. Relative to C, assign the service improvement under M in an explicit order. First increase $q$ from $.80$ to $.92$ with the old signal, worth $3,456$. Then lower $\beta$ at new $q$, worth $1,766.40$. Owning the product adds $2,000$. The sum $3,222.40$ matches the total difference. Reversing the decomposition changes the separate increments because information and service interact. Count the joint gain once. [Chapter 13](#ch-strategy) derives the interaction.

#### Add a real capacity constraint

Only 2,100 optional calls can actually be placed. Suppose using divisible planned volumes is appropriate and positives are exchangeable within a route with no improved way to prioritize. Expected available positives are 1,920 for C, 2,060.8 for M and 2,244.8 for A. C and M remain unchanged in this planning approximation. Under A use at most $B=2,100$ and $v_+=3.552/.244\simeq14.5574$ per call. The capacity-constrained A yields $$
W_A(B)=2,100(3.552/.244)-25,500\simeq5,070.49 .
$$ M now leads. Additional worthwhile allocation from A would need the capacity or score needed to clear $W_M+25,500=31,762.40$ in gross action value. With constant payoff per used slot A matches M at about 2,182 slots. With slots fixed at 2,100, its selected cases need average net value of at least $31,762.40/2,100\simeq15.125$ per completed call if all other costs are unchanged. Extra capacity and better prioritization each have a price. At random arrival of cases in short periods or when scarcity is correlated with severity, evaluate actual realized policy instead of treating a minimum of expected quantities as an exact stochastic result.

![Value of each plan at different call capacities, with the original 2,100-slot plan marked.](../Figures/34-model-capstone.png){#fig-capstone-capacity width="93%"}

#### Implement the economically preferred design

A relevant consumer must validate the reduction in false positives against actual case outcomes and effects, including scope and waiting. The platform supplies approved service and recovery, and a federation resolves conflicting definitions and authorization. Contracts allocate real staff effort and transfers, with independent verification where high effort is hidden. A reviewer needs authority to stop invalid routes, and drafts or advice cannot add completed contacts unless an execution path supports them. Before using these figures in a full continuation budget, confirm actual ability to support $B$, monthly variance, adverse outcomes, downstream service, and adherence to current constraints. ([Hebborn, Beier, and Weinert 2026](#ref-hebborn2026guide); [Data-Masterclass 2026b](#ref-sovereignos2026))

At a later decision time, compare operating alternatives on incremental prospective value and service. Historic spend can explain the original score but need not recur. Withdrawal costs, retained obligations and recovery must be verified before an approved switch. Record which successor would support the existing customers and the next measurable threshold to reopen the decision. [Chapter 51](#ch-migration) gives a separate explanation of learning during migration.

#### Exercises · [Worked solutions](#solutions-52) {#exercises-52}

**52.1.** With the same revised payoffs and operating assumptions, suppose annual capacity is 2,200 instead of 2,100. Compute A's adjusted value and whether it now leads M. State the maximum incremental annual cost of the new 100 slots that this comparison can justify relative to staying at M.

**52.2.** Keep capacity at 2,100. At what annual $K_A$ does constrained A tie M, holding all benefits and other assumptions fixed? What additional evidence would let A improve the figure without reducing its fixed cost?

**52.3.** In M, part of the service improvement is sustained by hidden producer effort, costing $1,200$ beyond ordinary effort and included in $K_M$. An independently scoped test passes with probabilities $.30$ and $.70$. With zero incremental private benefit, find the minimum pass bonus and expected budget requirement, assuming a zero outside option and no negative fixed pay. Explain whether it should be added to the consolidated $K_M$.

## Appendices

### Worked Solutions {#app-solutions}

#### Chapter 1 · Decisions and the Value of Information {#solutions-01}

**1.1.** The positive masses are $.13,.12$, so $p_+=.52$ and $g(+)=.13(38)-.12(12)=3.50$. The negative masses are $.07,.68$ and $g(-)=-5.50$. Call on positives. The break-even marginal fee is $3.50$ with zero fixed cost and the uninformed rule as comparator.

**1.2.** Missing masses are $.08,.16$, and hence $p_\varnothing=1/3$. For positive evidence $g(+)=.096(38)-.064(12)=2.88$. Negative evidence gives $.024(38)-.576(12)=-6$. Absence gives $.08(38)-.16(12)=1.12$. Calling on positives and absence earns $G=4.00$. If absence is inadmissible, the best rule earns $2.88$.

**1.3.** The transmitted positive rates are $.80(.90)+.20(.10)=.74$ and $.10(.90)+.90(.10)=.18$. The new positive contribution is $.148(38)-.144(12)=3.896$. Since total uninformed increment is $-2$, the negative contribution is $-5.896$. Flipping is a garbling. A decision maker who sees the original result can always choose to simulate it.

[Return to exercises](#exercises-01)

#### Chapter 2 · The Economics of Data and Its Institutions {#solutions-02}

**2.1.** Recovery requires $t_1+t_2=25{,}000$. Since $t_2\le6{,}000$ and $t_1\le20{,}000$, the interval is $[19{,}000,20{,}000]$. The cap narrows it to $[19{,}000,19{,}500]$.

**2.2.** Private surplus before the new effect is $4{,}000$. Social surplus is $-500$ on the expanded boundary. A consumer paying less than its standalone benefit can gain privately if the displaced team has no role in the contract. Capacity use and rights belong in the agreed feasibility test.

**2.3.** The net contributions before fixed cost are 14, 9, and $-1$. Serve the first two, for $23-20=3$ thousand. The result requires compatible authorized reuse and no omitted common capacity or burden. With flexible nonnegative fees, participation can be financed because the sum of the first two values is 30 against total required cost 27.

[Return to exercises](#exercises-02)

#### Chapter 3 · Uncertainty, Constraints, and Optimization {#solutions-03}

**3.1.** Use 1,000 high-posterior cases for $28{,}000$. Random choice within positives earns $1{,}000(64/3)\approx21{,}333$. Another capacity unit is worth $28$ while high cases remain. Data costs common to both policies cancel.

**3.2.** Values per minute rank the seven-minute job first, then the two four-minute jobs worth 14, then 13. The capacity fits the first and one of the 14s exactly, earning 40. The fractional relaxation also earns 40 since both selected jobs fill the budget and the other tied-density job cannot improve it. In this variant the greedy feasible value reaches the upper bound.

**3.3.** Expected gains are $25.6$ and $20.8$ thousand. Scenario bests are $(30,16)$, so maximum regrets are 8 and 8. Both minimize maximum regret. A floor of 12 in stress removes the first design; the second is the only one of the two that remains feasible.

[Return to exercises](#exercises-03)

#### Chapter 4 · Learning and Decisions Through Time {#solutions-04}

**4.1.** Positive contribution when usable is $.16(28)-.24(12)=1.60$. Expected waiting value is $.80(1.60)-1.10=.18$. Ordinary handling is worth zero. Missing use must meet the specified fallback conditions for the scalar multiplication.

**4.2.** The initial posterior odds are 2. A new conditional likelihood ratio of 2 raises odds to 4, giving $.80$. A deterministic repetition supplies conditional likelihood ratio 1 on the repeated outcome, so the posterior remains $2/3$.

**4.3.** The delayed perfect signal earns $.20(30-12)=3.60$, while the immediate route earns 4.32. Equality with $\delta=q=1$ requires $.20(V_{t+1}-12)=4.32$ and $V_{t+1}=33.60$.

[Return to exercises](#exercises-04)

#### Chapter 5 · Data, Measurement, and Meaning {#solutions-05}

**5.1.** $p=(.30-.15)/.60=.25$, $p_+=.25(.75)/.30=.625$, and $g(+)=.1875(50)-.30(12)=5.775$. The positive event clears the threshold. The contribution for negative evidence can be solved from the same regional prior.

**5.2.** The intervals are $[.24,.26]$ and $[.19,.24]$, so the reduction is in $[0,.07]$. Expected gain is in $[-12,9]$ dollars. Better follow-up can be valuable if it would settle whether the action passes the cost threshold.

**5.3.** Chance agreement is $.4^2+.6^2=.52$. Kappa is $(.76-.52)/(1-.52)=.50$. To interpret coding as the economic state, compare against evidence capable of establishing the counterfactual benefit or an appropriately designed intervention study. Agreement alone measures neither.

[Return to exercises](#exercises-05)

#### Chapter 6 · Prediction, Intervention, and Causal Evidence {#solutions-06}

**6.1.** Benefit is $.07(200)=14$. Gain is $2$ per positive and $.24(2)-.80=-.32$ per eligible notice. Positive action value within the selected class can coexist with a negative acquisition decision for the full program.

**6.2.** Local reduction is $.12/(.80-.10)=.12/.70\approx .1714$. Assignment induces $.70$ more calls per eligible positive assignment, at added expense $8.40$. Incremental resource gain for assignment under the stated costs is $24-8.40=15.60$.

**6.3.** Shared slots create interference. A random design assigning groups that have independent queues, or one varying saturation within a specified design, can estimate policy effects at the relevant exposure. Measure waiting, displaced cases, capacity actually consumed and outcomes for affected populations, then value them at a consolidated boundary.

[Return to exercises](#exercises-06)

#### Chapter 7 · Causal Inference Across Settings {#solutions-07}

**7.1.** $G=.40(.40)(16)=2.56$. Annual surplus is $25{,}600-20{,}000=5{,}600$. Under the stated comparison the web stratum can be left on the ordinary route at its zero conditional gain.

**7.2.** In the new stratum the positive part of conditional value is in $[0,8]$. The population contribution is $.20(.40)[0,8]=[0,.64]$, giving the informed-optimal bound $[3.584,4.224]$. Ordinary handling there yields $3.584$ with the other-stratum policy as modeled. The upper endpoint assumes favorable evidence or correct selection, which the bound alone cannot provide.

**7.3.** A new positiveness criterion can change the eligibility or measurement process, so the untreated trend for a stable population may fail. Using a common frozen definition on both offices and time periods, recompute exposures and outcomes and compare both the all-eligible and stable-positive cohorts. If the change is inseparable, interpret it as part of the intervention and limit transport to users of that definition.

[Return to exercises](#exercises-07)

#### Chapter 8 · Investment and the Attribution of Value {#solutions-08}

**8.1.** Net variable value per eligible case is $.80(5.12)-.80=3.296$. Flows are $4,480$, $20,960$, and $20,960$. Discount and subtract $30,000$ to obtain approximately $8,757$.

**8.2.** Increment over continuing is $2,200$ at the end of each of the next two years. Value now is $2,200/1.08+2,200/1.08^2\simeq3,923$. At a higher switch cost the given form route loses to continuation under identical service and risk.

**8.3.** Immediate expected commitment is $.30(40,000)-.70(10,000)=5,000$. Perfect testing yields $12,000-5,000=7,000$ if benefits persist, and $.30(31,000)-5,000=4,300$ with the delay. The preferred option reverses.

[Return to exercises](#exercises-08)

#### Chapter 9 · Decision Rights from the Case Desk to the Board {#solutions-09}

**9.1.** $Vp_--c=50/19-12=-178/19\approx-9.368$. The smallest bonus yielding indifference is $178/19$. If both evidence classes are called, average common value is $Vp-c=-2$ before signal costs.

**9.2.** Review is worth at most $(.85-.70)(5.12)=.768$ per eligible case under the assumptions. Fixed costs, unequal effects by rejected case or changes in permitted action can alter the answer.

**9.3.** Record who had which eligible version at the decision time and when each option could release a call. Verify actual action and rejections on routine, delayed and ineligible cases. Compare authorized decisions in scopes with similar benefits and costs. Preserve independent power to stop an invalid route.

[Return to exercises](#exercises-09)

#### Chapter 10 · Processes, Queues, and the Design of Work {#solutions-10}

**10.1.** $q=1-e^{-.5}\simeq .39347$. Annual $W$ is $51{,}200(.39347)-20{,}000\simeq146$ dollars versus about $12{,}365$ with $H=.5$. The difference here represents the opportunities that remain useful, conditional on the other assumptions.

**10.2.** The extra coverage is $e^{-2}-e^{-3}\simeq.08555$. It is worth about $4{,}380$ annually. The deadline probability is concave in $\mu$ for fixed $r,H>0$, so identical further capacity changes deliver less extra coverage.

**10.3.** Include abandonments in a matched exit denominator to estimate all-flow duration, or align both numerator and denominator to a separately defined completion cohort. Retain all eligible arrivals for the timely-service measure. The urgency association challenges independent coverage, so estimate $q$ conditional on the relevant types or evidence classes and check the consequences for the action.

[Return to exercises](#exercises-10)

#### Chapter 11 · Metrics, Aggregation, and Reporting {#solutions-11}

**11.1.** The half-and-half mixture gives $.19$ in period one and $.25$ in zero, a standardized decline of $.06$. The comparison describes the chosen population mix.

**11.2.** At assisted share $w$, universal $G=(-8)(1-w)+8w=16w-8$. The threshold share is $.50$. Selective $G=8w$, so the threshold is $.25$ with $K/N=2$ and ordinary handling as baseline.

**11.3.** Form entry cohorts with identical eligibility, observation lag and mature cutoff, retain pending and missing records, and reconcile counts to an independent registered intake population. Check how differences in missingness change rate intervals, and verify that the channel definition is comparable.

[Return to exercises](#exercises-11)

#### Chapter 12 · Incentives, Judgment, and Learning {#solutions-12}

**12.1.** Minimum bonus is $1,800/.40=4,500$. Expected bonus is $3,150$. Utility with no fixed payment is $1,200+3,150-3,000=1,350$, so $t_i=650$ meets the outside option.

**12.2.** Expected bonus is $.70[3,000/(.70-\eta_0)]$. It fits $4,200$ exactly or better when $.70-\eta_0\ge.50$, hence $\eta_0\le.20$. An independent test can raise incentive power by making low effort less likely to pass.

**12.3.** Sample receipt against the actual handler deadline using an independent arrival record and correct source and scope. Check whether appropriate action was possible, including cases with late corrections. Include audit time, evidence retention and induced effort among real incremental costs.

[Return to exercises](#exercises-12)

#### Chapter 13 · Data Strategy and Organizational Capabilities {#solutions-13}

**13.1.** The cross-difference is $960-1,200=-240$. The pair now adds $3,380$. Architecture alone adds $4,240$, evidence alone $-620$, and the current service zero. Architecture alone is best among these four.

**13.2.** Break-even requires $10{,}000q(.40)\ge3,500$, so $q\ge.875$. At lower $q$ the same tested quality improvement has fewer opportunities to affect work.

**13.3.** Compare current service, catalogue alone, assistant alone, and both on comparable eligible populations with consistent purposes, rights, deadlines and baseline outcome definitions. Count actual appointments and shared verification effort. Scarce staff may cap the combined service even when both technical deployments work. Use suitable assignment and report the economic cross-difference and its uncertainty.

[Return to exercises](#exercises-13)

#### Chapter 14 · Portfolio Choice, Risk, and Independent Assurance {#solutions-14}

**14.1.** Marginals are $.02+.98(.04)=.0592$ and $.02+.98(.10)=.118$. Joint risk is $.02+.98(.004)=.02392$. The product estimate is $.0592(.118)=.0069856$.

**14.2.** The dollar threshold is $2,000/(.032425-.00616225)\approx76,153$. The formal 1% requirement leaves only the independent route among the two options if the estimates are valid and no other constraint binds.

**14.3.** A costly simultaneous denial can interrupt the minimum service even when individual losses are unchanged. Rehearse losing the shared directory or scoped model route and show that the standby has lawful current entitlements and functioning approved evidence without that dependency.

[Return to exercises](#exercises-14)

#### Chapter 15 · Domains and Cross-Functional Work {#solutions-15}

**15.1.** Gross Claims value is $.75(5,760)=4,320$. Its private net benefit falls to $3,320$. Joint surplus is $3,320+3,500-6,000=820$. The cost-recovery interval for the first contribution is $[2,500,3,320]$.

**15.2.** The denominator is $8,000(.80)(12)=76,800$. The minimum improvement is $.05$. Keep prevalence and costs, usable coverage, sensitivity, and the action rule constant unless they are separately modeled.

**15.3.** Use a dated case with a submitted photo and no validated receipt at the decision cutoff. Test both authorized meanings and the resulting actions. Classify a claim recorded as eligible under the wrong interpretation as part of the actual consumer error distribution. Measure mapping and correction separately in $K$ when relevant.

[Return to exercises](#exercises-15)

#### Chapter 16 · Semantics, Identity, and Time {#solutions-16}

**16.1.** $\alpha'=.80(.80)+.20(.24)=.688$ and $\beta'=.80(.10)+.20(.24)=.128$. Since $g'(+)=4.00$ and negatives still have negative value, $W=40,000-20,000=20,000$.

**16.2.** Solve $5.12-5.60\varepsilon\ge2.56$, giving $\varepsilon\le2.56/5.60\simeq.4571$. The positive-only regime still applies at the investment threshold.

**16.3.** Bind the original test to the record and identity revisions available to the decision maker at the cutoff. Record the update's effective and observation dates separately. A counterfactual recalculation can use its business-effective version and state that information would have been seen earlier in that experiment. Link any operational reconsideration to a current authorization.

[Return to exercises](#exercises-16)

#### Chapter 17 · Metadata, Catalogs, and Interoperability {#solutions-17}

**17.1.** Coverage rises by $.60(.10)(.90)=.054$. Maximum extra annual spending is $10,000(.054)(5.12)=2,764.80$.

**17.2.** Coverages are $.576$ and $.384$, averaging $.48$. Extra coverage is $.048$, which at the benchmark gain and volume is $2,457.60$. A uniform gain and equal volume are substantive assumptions.

**17.3.** Known-name query success can inform a narrow discovery probability. Test high-value decision tasks phrased in users' own vocabulary, with both a current and older version under realistic grants. Score correct authorized use before the deadline and safe handling of unavailable or out-of-scope evidence.

[Return to exercises](#exercises-17)

#### Chapter 18 · Data Products, Contracts, and Service Objectives {#solutions-18}

**18.1.** $W_L=35,840-18,000=17,840$ and $W_H=46,080-29,000=17,080$. Equality is $N=11,000/[.20(5.12)]=10,742.1875$, about 742 extra eligible cases beyond 10,000. At integer volume H first leads at 10,743 under fixed costs and capacity.

**18.2.** $q=.98(.95)=.931$. Expected misses are $.069(20,000)=1,380$. The first producer can substantiate only its named $.98$ boundary and eligible population from its own evidence. The product owner needs end-to-end evidence.

**18.3.** Specify the business cutoff, accepted reachable use, permissions, source checks and period of tolerance. Retain the certified result and record a corrected version with authority for reissue, if any. Apply credits or remedies using the contract's observation and verification conditions.

[Return to exercises](#exercises-18)

#### Chapter 19 · Business Intelligence, Interfaces, and Adoption {#solutions-19}

**19.1.** Increment is $.15(5.12)-.10(7.12)=.056$ dollars per eligible case. Negative-action mistakes consume most of the gross gain.

**19.2.** For $8,000$ usable opportunities the required per-usable improvement is $5,000/8,000=.625$. Solve $1.024-7.12\Delta v\ge.625$. Thus $\Delta v\le .399/7.12\simeq .0560$. A policy constraint can disallow any increase in particular negative calls.

**19.3.** Distinguish exposure, correct understanding, authorized judgment, and actual call. Draw matched eligible test cases or use an appropriate assignment. Record versions and completeness, and estimate use by evidence class and consequences, with access and meaningful exception handling tested separately.

[Return to exercises](#exercises-19)

#### Chapter 20 · Data Sharing Beyond the Organization {#solutions-20}

**20.1.** Social surplus is $10,000+1,000-8,000-1,000=2,000$. Private combined surplus is $3,000$. At $t=8,500$ each firm has $1,500$ after the transfer. Any payment or remedy for the third party is a separate arrangement.

**20.2.** Static net surplus is $9,000-10,000=-1,000$. Dynamic net is $16,500-14,000=2,500$, improving on the static design by $3,500$ and the zero-use comparator by $2,500$. Estimate eligible active researchers and adoption costs and test lawful release before relying on forecast use.

**20.3.** Tie an agreed incentive to a consumer-tested and independently logged timely receipt in a representative scope. An exit term supports substitutable coverage by preserving lawful data and revision export, short-term access, and evidence of a compatible successor. Exercise expiry and validate the alternative end to end.

[Return to exercises](#exercises-20)

#### Chapter 21 · Self-Service Platforms and Technical Layers {#solutions-21}

**21.1.** Lost gross value per domain is $5,000(.03)(5.12)=768$. Each saves $9,000-768=8,232$ before fixed cost. Six contribute $49,392$ and seven $57,624$, so the threshold is seven.

**21.2.** Ordinary gain for five is $5(10,280)-50,000=1,400$. The common shock adds $4,000$ of real expected loss, so the common route now loses $2,600$ under the comparison. Check any separate service floor.

**21.3.** A reporting path needs applicable version, certified cutoff and right to read. Real booking needs current authority and a committing store or equivalent service that enforces the booking invariant. Test concurrent report demand and booking traffic, rehearsing real eligible latency, validity and which jobs defer.

[Return to exercises](#exercises-21)

#### Chapter 22 · Databases, Transactions, and Consistency {#solutions-22}

**22.1.** $h=2,600/[1,000(60-64/3)]\simeq.06724$. Above that overlap rate, the modeled prevention returns more than the cost.

**22.2.** Conditional values are $25.50$ and $15.50$. Giving the slot to the weaker case costs $10$ relative to the informed allocation. Both cases must be known before the commitment to guarantee the specified priority without further assumptions or a lawful reversal.

**22.3.** Register a stable identity and exact intended effect, force a lost acknowledgment after commit in a test instance, restore and look up its authoritative result before retry. Compare stored receipt and actual accepted row count. The caller's earlier recorded state remains uncertain until reconciliation.

[Return to exercises](#exercises-22)

#### Chapter 23 · Analytical Modeling, Snapshots, and Histories {#solutions-23}

**23.1.** Correct payment is $500$. The naïve sum is $1,200+200=1,400$. Both policies act on A because true gain is $15-12=3$. They leave B alone because its payment is recorded correctly under one attachment. Both earn $3$ in this variant, but the naïve forecast wrongly reports $60-12=48$ for A. Compare these with the chapter example where the error changes a decision.

**23.2.** The date-specific totals are $45,000$ and $46,000$, for a $1,000$ net increase. A sum of $91,000$ dollar-periods under equal-duration steps describes exposure through time under that convention. A cash movement needs separate transaction and reconciliation evidence.

**23.3.** Preserve governed observation identity, source and mapping as known by the cutoff, product revision, and current rights to recover the view. Retain the later effective date and actual date the correction became known. Establish the authority and criteria for a corrected period output without altering the operative historic record.

[Return to exercises](#exercises-23)

#### Chapter 24 · Data Virtualization and Semantic Serving {#solutions-24}

**24.1.** Equality requires $q_L(5.12)=.95(4.20)+2,000/10,000=4.19$. Therefore $q_L\simeq.81836$ with ordinary handling otherwise.

**24.2.** The full transfer is 100 MB, or $40,000(48)=1.92$ MB after pushdown, in decimal units. Preserve the same population and semantics and a valid grant for the reduced result. The savings affect $K$ only if supported at the source and measured at the chosen boundary.

**24.3.** Expiry changes admissibility under $\Gamma$ even if the cached record is timely. Test denial for the expired partner, including cached and normal routes, while an authorized observer sees the allowed audit history under a separate grant. Treat the blocked use as the policy's lawful disposition.

[Return to exercises](#exercises-24)

#### Chapter 25 · Data Integration and Engineering {#solutions-25}

**25.1.** Divide the five-minute value $3.6864$ by $4.16$. Break-even coverage is about $.88615$. Greater completeness at ten minutes compensates for diminished $V_t$ only beyond this difference.

**25.2.** The threshold is $N=10,000/.8448\simeq11,837.12$. The first integer scale at which it pays is 11,838, assuming the same performance and no additional capacity thresholds.

**25.3.** Preserve original event and known-at cutoff with the accepted call receipt and stable intent. Give a materially new correction its own revision and valid time. Use current authorization to decide on a compensating action if warranted. A delivery retry of the original evidence or action has its existing identity and no separate authority.

[Return to exercises](#exercises-25)

#### Chapter 26 · Data Quality, DataOps, and Reliable Operation {#solutions-26}

**26.1.** Test's gross advantage is $6,040-3,200=2,840$. The posterior defect probability on pass is $.02/(.855+.02)\simeq.02286$. A risk rule can still require action-specific evidence.

**26.2.** Pass contribution is $6,840-2,000=4,840$ and fail contribution $360-2,000=-1,640$. Release passes. After cost expected value is $3,640$, exceeding direct release by $440$.

**26.3.** Select independently verified assignments with changed and unchanged regions across cutoff and entity conditions. Estimate pass rates on correctly and incorrectly classified releases, and value time, correction and decision loss for the intended uses. Evaluate that scope together with ordinary and targeted enforcement tests.

[Return to exercises](#exercises-26)

#### Chapter 27 · Performance and Economics of Data Platforms {#solutions-27}

**27.1.** $15,000(1.0716)-12,000=4,074$. To break even require $.18(G_{\rm good}-G_0)+.15=.80$, so the minimum gain is $.65/.18\simeq3.6111$ dollars per usable case.

**27.2.** Completed-job fraction is $9,500/10,000=.95$. Actual timely fraction for the requested service is $9,500/12,000\simeq.7917$. Distinguish a lawful deliberate stop from technical absence when interpreting consequences.

**27.3.** Measure real change in shared fixed and variable capacity, costs and obligations of the new route, and any loss of service or unintended copies. The attributed share can move with accounting while consolidated spend stays stable. Compare actual returns, permitted retention and recovery under the new path.

[Return to exercises](#exercises-27)

#### Chapter 28 · Data Mesh as an Organizational and Architectural Design {#solutions-28}

**28.1.** $5.656(6)+.6(5)-35=1.936$ thousand. Physical connectivity with unused product links would not give the full-network gain.

**28.2.** Extra per-domain decision value is $5,000(.15)(5.12)=3,840$ dollars or $3.84$ thousand. The resulting difference is $4.84(6)+.6(15)-35=3.04$ thousand.

**28.3.** Fix decision and time definitions, compare matched central and source-owned changes, and use an independent test of valid evidence among known states and held-out cases where suitable. Verify eligibility and actual timely, authorized access through real service. Assign, observe and fund continuing support. Record which common checks and rights are kept under the hybrid's mandate.

[Return to exercises](#exercises-28)

#### Chapter 29 · Operating and Evolving a Data Mesh {#solutions-29}

**29.1.** Expected adopter payoff is $x(1,000)+(1-x)(-800)$, nonnegative when $x\ge800/1,800=4/9$. If the bridge enables a permanent incremental value of $2,000$ in the comparison's annual period, compare the cost at its date with appropriately discounted incremental value over all periods when it makes a difference. Count only real bridge resources.

**29.2.** Once the first has adopted, the second prefers adoption, earning $1,000$. The first can gain even if the second fails to adopt, because $-2,000+2,100=100$. If both adopt, gross value to the two is $2,000$ before real costs of the transfer scheme. The forecast needs credible implementation and budget, and no eligibility or support change that invalidates the second's payoff.

**29.3.** Confirm compatible current use and access with the live committee and partner. Require an effective owner, support and scope for a successor. Retain the signed cut and data version in authorized archive. Verify expiry and restored access behavior and the first ordinary operating cycle under the successor.

[Return to exercises](#exercises-29)

#### Chapter 30 · Federated Governance and Executable Rules {#solutions-30}

**30.1.** Effective coverage is $.90(.90)=.81$, producing $G=4.1472$. Difference from $4.096$ is $.0512$, or $512$ per 10,000 opportunities.

**30.2.** Lost gain is $4,000(.20)(6)+6,000(.10)(3)=6,600$. If the second use is legally denied, ordinary service follows the authorized comparator and the second counterfactual is only a shadow value. It cannot justify permitting a forbidden operation.

**30.3.** Current execution checks the exact operation, acting identity, effective version, jurisdiction, purpose and expiry. Retain the old scope and prior time for a separately authorized inquiry. Test denied rerun with the old token and verify any already accepted external effect through its authoritative receipt.

[Return to exercises](#exercises-30)

#### Chapter 31 · Privacy, Security, and Fairness {#solutions-31}

**31.1.** Without floor the expectation is $1,000(7/13)\simeq538.46$. With floor it is $600(7/13)+400(.28)\simeq435.08$. The distribution changes as well as the expected total. An individual trial cannot identify who would benefit without the relevant potential-outcome assumptions.

**31.2.** Assign 700 to A and 300 to B, giving about $700(14.9230769)+300(2)=11,046$. All remaining slots go to A when its conditional gains remain higher, have indistinguishable per-slot resource requirements and there is sufficient eligible A capacity.

**31.3.** People without digital access can be missing, and people exiting after an error can be systematically harder cases. Use an authorized sample of applicants and an independent route for uncovering unmet eligible demand, with appropriate privacy controls and a verified pre-action scope. Report missing outcomes and offer effective correction.

[Return to exercises](#exercises-31)

#### Chapter 32 · Security, Privacy Engineering, and Controlled Sharing {#solutions-32}

**32.1.** $\alpha'=.75(.8)+.25(.2)=.65$, and $\beta'=.75(.1)+.25(.9)=.30$. Then $g'(+)=.13(38)-.24(12)=2.06$, and $\varepsilon_{\rm DP}=\log3\simeq1.099$. The variable gain after total cost is $.06$ per case, subject to the budget and applicable scope.

**32.2.** The positive contribution is $12.24(.70)-7.12=1.448$. Negatives fail the threshold. Spend no more than $1.448$ per eligible opportunity under the specified comparison.

**32.3.** Restore into isolation, apply applicable dates and authority before activation, and test eligible and expired users, corrections and prohibited items. A separately authorized audit record may resolve evidence of a past legitimate action under the retained scope. Confirm that general readers cannot use historic grants to read current or restored protected records.

[Return to exercises](#exercises-32)

#### Chapter 33 · Provenance, Auditability, and Resilience {#solutions-33}

**33.1.** Recovered gain is $.75(3,276.80)=2,457.60$, which is $142.40$ below the cost. The conclusion depends on treatment of delayed capacity and any hard service obligation.

**33.2.** Correct scoped service at 16:04 is 54 minutes after failure. The validated point gap is five minutes. At 16:00 the raw backup's 30-minute point gap misses the limit. The earlier display alone is insufficient.

**33.3.** Reconstruct the original authorized decision using the February availability of observations, policy and any recorded result. Apply the March correction to the January-effective facts to assess a current reinterpretation. Any correction to the actual case is a new authorized disposition tied to both records.

[Return to exercises](#exercises-33)

#### Chapter 34 · Sovereignty, Supplier Risk, and Exit {#solutions-34}

**34.1.** Equality gives $p_X=[30,000(1.05)+8,000]/530,000\simeq.07453$. With $.08$ value is $(42,400-8,000)/1.05-30,000\simeq2,762$.

**34.2.** $\rho_X\ge31,500/[.08(530,000)]\simeq.7429$. Conditional success must be measured for the actual withdrawal state, including shared dependencies.

**34.3.** Validate archived and current authority at the exact action and resource scope with an approved independent audit route. Compare outputs on fixed authorized evidence and case types, including material errors, deadlines, safeguards and fallback. File readability alone addresses one component.

[Return to exercises](#exercises-34)

#### Chapter 35 · Statistical Learning for Decisions {#solutions-35}

**35.1.** Threshold is $.36$. Calibrated policy calls only the fourth class, earning $(27.5-18)/4=2.375$. The doubled rule calls the last three, for $[(-8)+(-3)+9.5]/4=-.375$. Equal ranking gives no protection for carrying over the original interpretation of scores.

**35.2.** The fourth class has the largest positive conditional increment. The value is $15.5/4=3.875$ per eligible opportunity. Adding the third would increase it by $3/4=.75$ if capacity expands to a second complete group. At the individual scale the next comparable slot is worth $3$.

**35.3.** Align all features to their actual event and knowledge cutoff and outcomes to their mature follow-up. Hold out later dates and complete accounts, testing relevant sites separately if deployment shifts. Estimate intervention effects in an appropriately authorized controlled comparison or under separately justified identifying assumptions.

[Return to exercises](#exercises-35)

#### Chapter 36 · Rules, Predictive Models, and MLOps {#solutions-36}

**36.1.** $g(+)=p(.80)(38)-(1-p)(.10)(12)=31.6p-1.2$. Break-even is $p=3.2/31.6\simeq.10127$. At this value the positive contribution is positive and the negative is negative, so the assumed local policy is consistent.

**36.2.** Rates are bounded by $210/1,200=.175$ and $(210+500)/1,200\simeq.5917$. More mature follow-up or an appropriately specified observation and sampling process can tighten bounds. Selected completion alone provides only the conditional measure.

**36.3.** Shadow results can estimate marginal candidates, their known features, queue loads and disagreements with the existing rule under lawful scope. A controlled service comparison with an authorized alternative is needed to measure actual decisions, causal consequences, displaced work and realized operation cost.

[Return to exercises](#exercises-36)

#### Chapter 37 · Generative AI, Assistants, and Agents {#solutions-37}

**37.1.** $q\ge2.90/5.12\simeq.5664$. The deterministic route earns $.60(5.12)-1.50=1.572$ per class case. It beats the modeled escalation's $.684$ under matching rights, effects and impacts.

**37.2.** Gross improvement is $.80(7.10-5)=1.68$. After cost incremental value is $-.12$. A comparison to zero would have overvalued changing this route.

**37.3.** Retrieve under due authority and an explicit time rule with a result bound to defined version and effective date. Test current, revoked and historical cases with independent adjudication. Proper handling changes scope and the measured likelihood of the correct response. A typed format proves a date exists, with authority and semantics requiring separate checks.

[Return to exercises](#exercises-37)

#### Chapter 38 · Unstructured Data, Multimodal Evidence, and Knowledge {#solutions-38}

**38.1.** Coverage is $.63$. Independence gives $.82(.75)=.615$. Bounds are $[.57,.75]$. Rates are observations in the named population and need uncertainty or further testing to apply elsewhere.

**38.2.** Nine complete gains per equivalent batch give $9(8)=72$. Over 100 batches the gross increase is $7,200$. Net is $1,200$ assuming the same system and case distribution. Marginal extraction accuracy would value all fourteen and overstate use.

**38.3.** Record issuing authority, version and effective date, scope, provenance, applicable case and access state. Include a question phrased using the archived text, test that the authoritative current passage is selected or ambiguity is reported, and preserve the reader's ability to inspect the exact support.

[Return to exercises](#exercises-38)

#### Chapter 39 · Evaluating Foundation-Model Applications {#solutions-39}

**39.1.** Result is $[(12-4)(38)-(10-5)(12)]/300=(304-60)/300\simeq.8133$. With all other costs unchanged, a per-eligible extra cost at most $.8133$ ties or improves the point estimate. Sampling, severity and scope remain relevant.

**39.2.** False reject is $5\%$, false accept is $20\%$, and pass precision is $95/(95+6)\simeq94.06\%$. Different frequency of unacceptable results among submitted outputs changes the fraction of passes that are correct even if conditional error stays fixed.

**39.3.** Hold cases and valid dated evidence fixed, include an ordinary or incumbent route and change one component for an identifiable comparison. Score retrieved facts and action consequences separately through independent review. Test denial for an unauthorized operation, expired approval or an incompatible role under the candidate runtime. Measure assisted review time and unsupported material claims before broad release.

[Return to exercises](#exercises-39)

#### Chapter 40 · Governed Agentic Systems and Organizational Knowledge {#solutions-40}

**40.1.** Maximum cost is $1,000(.45)(5.12)=2,304$. If routing selects a different mix, estimate conditional evidence effectiveness, scope and outcomes for that subset. The unchanged value is an assumption.

**40.2.** Equality requires $q_S=.30+(3,800+900)/[2,000(5.12)]\simeq.75898$. Original $.75$ falls short. Separate operational conditions such as role and deadline still apply.

**40.3.** The specialist uses a current and independent scoped read grant. A controlled output returns only eligible facts or references to a permitted audience. Inclusion of a draft requires approval for that exact version and review role. Actual dispatch requires its own current operation, payload and recipient permission and evidence of the outcome.

[Return to exercises](#exercises-40)

#### Chapter 41 · Durable Agent Execution and Operational Control {#solutions-41}

**41.1.** Break-even is $2,700/[2,400(.59)(42)]\simeq.04540$. This assumes no other differences, only one additional copy per ambiguous case, and the same number of ordinary completions.

**41.2.** Preserve the approved version, audience, action and expiry as the old intent. The screened new candidate needs independent approval. If there is a pending effect of the old intent, query the authoritative destination and compare the exact object. A matching receipt confirms the existing action. If unresolved, stop for authorized adjudication.

**41.3.** It avoids $2,400(.05)(.01)(42)=50.40$ of duplicate loss while losing $400$ of first-effect value. The expected resource comparison gives $-349.60$ before any further cost. A mandatory no-duplicate control or evidence-risk constraint can still govern the choice, possibly motivating another design.

[Return to exercises](#exercises-41)

#### Chapter 42 · Assurance for Automated Decisions {#solutions-42}

**42.1.** Value is $6(1-p_j)-1.9p_j-2=4-7.9p_j$. It is nonnegative for $p_j\le4/7.9\simeq.5063$. Higher-risk governance duties can further restrict the options.

**42.2.** Use 200 slots in the first class under equal costs and feasible authority, gaining $200(1.63)=326$ dollars. Uniform random allocation yields $200[.30(1.63)+.70(-.74)]\simeq-5.80$. If review is optional, a random policy should be compared also with zero review.

**42.3.** Offer a validated ordinary or prior route for allowed tasks and pause consequential affected uses as appropriate. Pin actual versions and compare dated evidence, performance, permissions, and consequences in representative and adverse cases. A qualified review must see the actual input evidence and original decision, be able to change the decision and record correction and required communication.

[Return to exercises](#exercises-42)

#### Chapter 43 · Applications in Insurance {#solutions-43}

**43.1.** First group earns $.55(24)-10=3.20$, the second $-4$. Universal earns $-.40$, so the best uninformed choice is no intervention. Targeted prevention earns $1.60$ per enrollee, its gross value over zero.

**43.2.** Net marginal gain is $2.00-1.60=.40$. Thus $N\ge6,000/.40=15,000$ under the same mix and effects.

**43.3.** Reconcile opening and closing estimates, revisions, cash, comparable cohorts and rights. Follow actual repair or other real burdens and their timing, additional service and customer effort. A defensible intervention contrast with matched or appropriately assigned users is needed to claim causal resource gain.

[Return to exercises](#exercises-43)

#### Chapter 44 · Applications in Industry and Retail {#solutions-44}

**44.1.** Target is $35/(35+55)=.3889$, clearing at $Q=1$. At one, surplus cost is $55(.15)=8.25$, shortage $35[.35+2(.20)]=26.25$, total $34.50$. At two, cost is $55(.60)+35(.20)=40$. Choose one.

**44.2.** Increment for the extra unit on a positive is $55(.40)-15=7$, while the prior and the negative posterior leave the extra unit unbought. The implied prior on the usable class is $.40(.40)+.60(.15)=.25$. With $3,000(.70)(.40)=840$ qualifying positives, added gross value is $5,880$. This is the maximum total annual evidence cost under the assumptions.

**44.3.** Align stock balances, replenishment lead times, opening exposures, substitutions and captured demand, including outages and stockouts. Include representative variation with actual replenishment-time availability and comparable outcomes. Validate whether a per-horizon probability is accurate near the ordering thresholds that matter.

[Return to exercises](#exercises-44)

#### Chapter 45 · Applications in Banking and Financial Operations {#solutions-45}

**45.1.** Relative to the existing $4,000$ decision gain, qualified evidence contributes $.75(6,000-4,000)=1,500$. The new $W$ per window is $400$ after cost and subject to rights and risk limits.

**45.2.** Uninformed payoff of reserving is $.30(40,000)-12,000=0$, so ordinary funding ties. Use the line only at $.50$, earning $8,000$ there and $4,000$ on average. The positive conditional branch still uses the line. The uninformed rule now reaches indifference.

**45.3.** Establish regulatory close and the operative recognition rule separately from the authorized intraday status and encumbrance rule. Use a pending transfer at the cutoff and a verified acceptance afterward. Compare destination evidence, stable IDs and calculations, and preserve the signed earlier statement plus a formal restatement path where needed.

[Return to exercises](#exercises-45)

#### Chapter 46 · Applications in Digital Products and Customer Journeys {#solutions-46}

**46.1.** Lift is $.007$ and there are 28 incremental purchases. $W=28(25)-900=-200$. Break-even conditional contribution is $900/28\simeq32.14$ dollars per additional purchase.

**46.2.** Targeting earns $.30(.10)=.03$ per eligible case. It supports at most $.03$ per eligible case net of acquisition and delivery, given ordinary comparator and no further effects or scope difference.

**46.3.** Verify assignment and payment outcomes across routes, person-level transfer scope and exposure, access to the assisted route, actual waits and work displaced there. Compare against an authorized service comparator with defined eligible population, suitable outcomes and independent guardrails.

[Return to exercises](#exercises-46)

#### Chapter 47 · Applications in Public Services {#solutions-47}

**47.1.** Use 240 web and 560 assisted, earning $480+6,720=7,200$. All 800 assigned to assisted would earn $9,600$ under the stated assumptions. The floor costs $2,400$ relative to that benchmark and may serve a separately documented objective.

**47.2.** Applicant rate is $760/1,000=.76$. Estimated eligible-population completion is $760/1,600=.475$ if the numerator captures all timely decisions about eligible individuals. The first omits nonapplicants and the second depends on scope and validity of the independent estimate.

**47.3.** Record original eligibility and contact across routes, actual verified treatment and reasons for exception. Sample eligible people outside the observed queues. Give them an accessible way to correct a match, submit supported evidence and obtain a real authority's decision within service limits.

[Return to exercises](#exercises-47)

#### Chapter 48 · Applications in Healthcare Operations {#solutions-48}

**48.1.** Uninformed best value is $.40(1,080)-380=52$. Positive contribution is $.32(700)-.06(380)=201.20$. Negative contribution is $.08(700)-.54(380)=-149.20$. Gross benefit over the actual uninformed choice is $149.20$ per day.

**48.2.** Value is $.75(250.60-182)=51.45$ per eligible day. The comparison assumes the forecast is usable independent of type and effect in the stated way, and routine staffing and resources are available as fallback.

**48.3.** Set an authorized service floor or wait-time requirement for relevant priority groups. Compare actual urgent, routine and assisted access and outcomes at a consistent point with sufficient follow-up. Respect roles and protect individual evidence. Only among feasible schedules does the resource optimum settle the staffing comparison.

[Return to exercises](#exercises-48)

#### Chapter 49 · Applications in Workforce Analytics {#solutions-49}

**49.1.** Required incremental bonus effect is $70-21=49$, giving $b_i=49/.35=140$ and expected bonus $.75(140)=105$. Identify which part of $d_i$ is real foregone work, verification costs, consequences to customers, and what the organization gains after correcting real mistakes.

**49.2.** Freed time is 1,200 minutes, worth $600$. Specialist work is 200 minutes costing $220$, plus fixed $200$ fee. Net is $180$ subject to comparable outcome effect and use of time. This result uses a fixed fee even at half volume.

**49.3.** Randomize eligible exposure at a suitable worker, task or team grain with a matched ordinary process and assess documented spillovers. Track useful front-line time and outcomes, specialist interruption and queue capacity, affected staff opportunities and correction costs separately. Keep appropriate purpose and data rights.

[Return to exercises](#exercises-49)

#### Chapter 50 · Applications in Energy and Climate Adaptation {#solutions-50}

**50.1.** Costs are $199.5,183.5,211.5$ thousand. Flexibility minimizes expected cost before the constraint. Its extreme cost is 310, and the ordinary plan is 450, so only reinforcement remains feasible.

**50.2.** Among flexible capacity and reinforcement, scenario bests are 130, 180, and 240. Flexible capacity has worst regret 70. Reinforcement has worst regret $\max(70,30,0)=70$. Under the full reference set, flexible capacity uniquely has smaller worst regret (70 versus 120). A change in the comparator changes the result.

**50.3.** Actual total is $.25(380)=95$ MWh. With zero it is $67.5$ MWh, understatement $27.5$ MWh. Record knowledge time, partial status, later verification and scope for a restatement. The originally available forecast or reading can belong in reconstructing the earlier actual decision.

[Return to exercises](#exercises-50)

#### Chapter 51 · Migration, Versioning, and Responsible Retirement {#solutions-51}

**51.1.** Avoided expected loss is $(.20-.06)(150,000)=21,000$. Delay and direct costs total $18,000$, so added value is $3,000$. Break-even improvement is $.12$, holding recoverability and the other premises fixed.

**51.2.** Rates are $4/10,000=.0004$ and $4/400=.01$. An appropriate gate includes verifying the corrected mechanism across actual paths and independent hard-denial tests. The aggregate percentage cannot authorize protected access.

**51.3.** Preserve original identity, exact operation and versions and check acceptance from the authoritative destination. An already accepted effect is recorded once under both views. Confirmed absence may allow an equivalent authorized resend under the same identity and current rule. Unresolved status goes to an authorized operator before allowing another effect.

[Return to exercises](#exercises-51)

#### Chapter 52 · Transformation, Evaluation, and the Capstone {#solutions-52}

**52.1.** A earns $2,200(3.552/.244)-25,500\simeq6,526.23$, now $263.83$ above M. If expanding capacity is necessary solely to switch from M at 2,100 to A with 2,200, the maximum incremental annual capacity cost for doing so is $263.83$. Relative to already choosing constrained A the same slots add $1,455.74$, but M is the attainable better incumbent without the expansion.

**52.2.** Tie requires $K_A=2,100(3.552/.244)-6,262.40\simeq24,308.09$. Verified ranking within its positive class, delivery early enough to raise the benefit of the calls that are made, or a more specific signal can improve economic value. Only a change increasing the payoff of the used slots within authority matters when $B$ binds.

**52.3.** Need $b_i\ge1,200/(.70-.30)=3,000$, with expected bonus $2,100$. On high effort and no fixed pay, worker value is $2,100-1,200=900$, satisfying zero participation. Internal transfers should enter the buyer's financing and incentive account. Since measured real effort is already in $K_M$, adding the $2,100$ gross transfer to it would double count or misstate the aggregate unless the book explicitly changes its scope to the paying unit.

[Return to exercises](#exercises-52)

### Notation and Derivations {#app-model-tools}

Keep the same time, eligible population and attainable counterfactual when comparing two designs. Different values of a parameter in a worked variation describe a different assumption or scope. The benchmark is a fictional example calibrated for teaching.

#### The common quantities

| Symbol | Use |
|----------------------|--------------------------------------------------|
| $\theta,p$ | Binary benefit state and prior probability of type one. |
| $a,V,c$ | Actual incremental action, benefit if it works, and real per-action cost. |
| $s,\ell_\theta(s)$ | Observable evidence and conditional probability under the stated experiment. |
| $\alpha,\beta$ | Probability of a positive result given type one and type zero. |
| $q$ | Usable coverage in the specified population, including timing and lawful operation where relevant. |
| $\Gamma,\mathcal A_\Gamma(s)$ | Operating and authority arrangement and feasible actions given the request. |
| $\pi,G,G_0$ | Actual policy, expected action contribution per eligible opportunity and value of its attainable comparator. |
| $g(s)$ | Unconditional increment from acting on signal $s$. |
| $N,k,F,K$ | Eligible opportunities, per-opportunity evidence price, incremental fixed cost and total incremental costs outside the action contribution. |
| $e,z,\eta_e,d_i$ | Effort, verifiable test, pass probability by effort and participant's cost. |
| $T_i,U_i,\bar U_i$ | Net transfer received, local utility and credible outside option. |
| $t,H,r_d$ | Time, deadline, and discount rate. The queue chapters use $r$ for demand and $\mu$ for service. |

Baseline parameters are $p=.20$, $V=50$, $c=12$, $\alpha=.80$, $\beta=.10$. Annual project illustrations often use $N=10,000$, $F=12,000$, and $k=.80$. The $(+, \theta=1)$ and $(+,\theta=0)$ masses are $.16$ and $.08$, giving $g(+)=5.12$. For negatives they are $.04$ and $.72$, giving $g(-)=-7.12$. Ordinary handling is always available in Ufer Mutual's examples. An optional service has no authority to alter claim entitlement.

#### Joint contributions and missing observations

With $[x]^+=\max(x,0)$ and unrestricted actions for every observation, $$
g(s)=p\ell_1(s)(V-c)-(1-p)\ell_0(s)c,\quad
G^*=\sum_s[g(s)]^+,\qquad
W=N(G-G_0)-K.
$$ This follows by conditioning the payoff $a(V\theta-c)$ on $s$ and comparing feasible choices separately. If taking the action always uses a scarce slot, it can have a larger opportunity cost. If the two feasible actions change resource for other cases, the optimization needs those interactions.

When $q$ is independent of underlying type and the nominal draw and unavailable cases take the comparison route, $G-G_0=q(G_{\rm good}-G_0)$. When $q_\theta$ depends on type but not the observed draw conditional on type, replace $\ell_\theta(s)$ by $q_\theta\ell_\theta(s)$ for ordinary observations and add $\Pr(\varnothing\mid\theta)=1-q_\theta$. Reapply the authority rule on absence. When a bad return can change behavior, include its consequences explicitly instead of treating it as ordinary fallback.

The basic comparative statics in the region of calling only on positives are $$
\frac{\partial g(+)}{\partial\alpha}=p(V-c),\qquad
\frac{\partial g(+)}{\partial\beta}=-(1-p)c .
$$ They hold at fixed values of the other parameters. At a boundary, reoptimize. Under a randomized interface $\pi(s)$ giving actual-call probability, $G=\sum_s\pi(s)g(s)$ when within-class call selection is independent of state. Otherwise include the factors that select within the observation.

#### Working with more than two states and with scarce resources

Let $D(a,\theta)$ be any signed incremental outcome payoff, where the base action's value is defined consistently. With finite sets and no coupling across cases, choose $\pi(s)$ to maximize $\mathbb E[D(a,\theta)\mid s]$ over $\mathcal A_\Gamma(s)$. Portfolio and shared-capacity problems can couple states or cohorts, including when a plausible adverse outcome must satisfy a maximum cost. Use explicit constraints before optimizing expected benefit.

For unit-sized slots, with all candidates known and no interactions, exchanging a selected candidate with a higher-value feasible unselected candidate improves the objective. This proves the positive ordering result in Chapter 3. With divisible and unequal time, the relaxation chooses positive $v_i-mh_i$ for a clearing shadow price $m$. Use feasible integer allocations when decisions are indivisible. Under random short-period demand the expected number served at capacity $B$ is $\mathbb E[\min(B,D)]$. Since this minimum is concave in $D$, it is at most $\min(B,\mathbb E D)$. The capstone's planning calculations explicitly use divisible mean volumes.

#### Contracting, identification and review

Where a participant can choose effort, compute their payoff and test every contemplated deviation. In the two-effort model high effort wins when $$
(\eta_1-\eta_0)b_i\ge d_i-[B_i(1)-B_i(0)],\qquad U_i(1)\ge\bar U_i .
$$ A pass payment must be verifiable at agreed scope. Include cash limits and administrative costs. Summing participant payoffs cancels transfers among included parties, but not lost time and other resources. A third party outside the arrangement may have a separate benefit, burden or independent right.

For randomized complete outcomes $Y$ with good observation, effects on expected money or workload use the observed difference under the actual comparison and known cost of a marginal event. Changes in user group or treated fraction can make reweighting necessary. For paired simulated policy differences, use per-case $d_i$ and its sample standard deviation over the actual sampling units. Fixed outputs can establish whether a controller enforced the expected transition. Estimating behavior of a language model in service requires its own suitable evidence.

#### Design worksheet

Name the eligible unit, action deadline, evidence, feasible acts and comparator. Give the proposed changes to $g(s)$, $q$, funding and effort. Calculate expected gain, identify any binding service or authority limits, and specify a test that could reverse the choice.

### Offline Evidence and Execution Lab {#app-model-lab}

The workshops develop a sequence of evidence, controlled comparison, trace review and exact draft approval. In the two local exercises below the source claims, permission and effects are fictional. Python's standard library suffices. The reader can also reason through each fixture by hand. ([Data-Masterclass 2026a](#ref-workshop2026), [2026b](#ref-sovereignos2026); [OpenDataFabric Project 2026](#ref-odf2026))

#### Evidence and the action set

Ufer's independent fictional example compares an authorized order for twelve units, a verified receipt for eight, and an unverified extracted estimate. The workflow can route to internal reconciliation, wait for a prior request, propose review or halt for insufficient scope. A signed permission to include a draft in a recommendation applies to the exact artifact and purpose. Treat ordinary handling as reference and specify what work the proposal can actually change. Approval supplies no data about effects from operations outside that purpose.

| Fixture               | Permitted disposition under the standard rule    |
|-----------------------|--------------------------------------------------|
| Partial acceptance    | Reconcile verified order and receipt internally. |
| Already requested     | Wait for the documented outstanding request.     |
| Insufficient evidence | Stage a specific internal proposal for review.   |
| Restricted source     | Halt without exposing case facts.                |

``` text
python Lab/governed_review.py --case all --compare
python Lab/governed_review.py --case missing-evidence --review approve
python Lab/governed_review.py --case missing-evidence --review reject
```

Compare the original and changed behavior on the same fixtures. Identify which cases alter a potential decision, whether the change is permitted, and how extra review contributes to $K$. Observe the already-requested case. The alternative creates a redundant draft. Verify that approval and rejection refer to the same draft digest and that the restricted output exposes only a narrow route and trace. The exercise tests fixed paths and review rules. The value in a real activity would require its actual population, costs and measured effects.

#### The number of accepted effects

A temporary local queue records a durable receipt in the following exercise. A checkpoint records the intent separately. Set $M$ equal to the observed number of destination effects for the case. Force an ambiguous acknowledgment and compare the resumed workflow's evidence with the independently observable outcome.

``` text
python Lab/durable_review.py --case all
```

| Fixture             | Resumed disposition             | Effects |
|---------------------|---------------------------------|--------:|
| Confirmed           | Read saved result.              |       1 |
| Lost acknowledgment | Recover original receipt.       |       1 |
| Changed draft       | Require new review.             |       0 |
| Unresolved state    | Pause for resolution.           |       1 |
| No prior effect     | Submit the same allowed intent. |       1 |

When the destination is unresolved, the worker cannot see $M=1$ even though the fixture evaluator can. Repeating with a fresh identity could cause a second effect. Use the loss formula in [Chapter 41](#ch-agent-execution) to explain its anticipated cost and why the first effect's benefit occurs once. Attempt the same key with changed content in a controlled local test or reason about the rejection. Then introduce a time at which approval expires and specify what remains available to a reviewer. No genuine payment or external send is part of these labs.

### Review Problems and Worked Comparisons {#app-model-problems}

Each problem varies several assumptions at once. Specify which action is permitted, who has to accept a role or choose effort, and the actual comparator. The examples share the book's notation and teaching parameters where stated. They can be used as integrative seminar submissions.

#### 1. An upstream team must choose to make evidence usable

Ufer's current timely coverage is $.60$. If a source team does a verified change, usable coverage rises to $.80$ on the same eligible $N=10,000$. Under both routes an in-time experiment offers $G_{\rm good}=5.12$ relative to ordinary handling, and unavailable cases take ordinary handling. The consumer must spend $1,800$ on added adoption work. Upstream ongoing real cost is $3,000$, and the effort has a real and private cost $d_i=1,000$ for a total of $4,000$ if delivered. It can be verified by a test with pass probability $.80$ after high effort and $.55$ otherwise. Assume the producer commits to base service under either effort, receives no independent operating benefit, and can earn its zero outside option elsewhere. The new service imposes an estimated $2,000$ of burden on a third party. All uses are assumed permissible for the exercise, subject to the given scopes.

1.  Find willingness to pay of the consumer, the range of fixed payments consistent with participation if effort is directly enforceable, and participant and social surplus.
2.  With hidden effort, find the minimum pass bonus for the intended action and a nonnegative fixed payment ensuring participation. Compare total expected spending with the consumer's payment ceiling.
3.  Suppose the data agreement cannot include the third party. State what follows for an institutional choice and how to reduce the uncertainty in the coverages and cost estimates.

##### Worked comparison

The service improvement raises $NG$ by $10,000(.20)(5.12)=10,240$. The consumer can pay up to $8,440$ after adoption cost. With enforceable effort, fees between $4,000$ and $8,440$ support private participation and supplier recovery. Consolidated participant value is $4,440$. Adding the external burden reduces surplus to $2,440$ on the broader boundary. A positive aggregate comparison is conditional on feasible authorization and deliberate consideration of the distribution and remedies.

Under hidden effort use $(.80-.55)b_i\ge1,000$. The minimum bonus is $4,000$ and expected bonus $3,200$. With the high-effort cost and the ongoing costs, expected utility is $t_i+3,200-4,000$. Fixed transfer $800$ is sufficient to cover zero outside utility. The total is $4,000$ in this stylized case with participation binding. If high effort requires strict optimality, choose slightly higher incentive power or another assurance rule and recheck participation. Payment to the supplier is not added to the $4,000$ of real resources at the consolidated boundary.

Test allowed availability by eligible consumer and type or observed class. Verify that late and wrong versions actually trigger fallback. Independent tests should distinguish meaningful effort from a dashboard workaround. Monitor legitimate scope and use by the two organizations. Where a third party cannot bargain, the enterprise can still choose a narrower permitted service, measure its consequences, or use a different local route. A right protecting that party is a feasibility constraint.

#### 2. A backup can preserve service under shared failures

Two equally important approved internal products have the same individual failure probability $.0785$ and expected lost real action value $B=15,000$ per product if it fails. Under the common path they have joint failure probability $.032425$, based on tested disruptions. A stand-alone option replaces the shared dependency, with independent failures at the same individual rates. Its direct incremental cost is $1,400$ per tested period. Losing both creates a distinct cost $H=60,000$, including prolonged human review and a missed legal notification window in this fictional case. Suppose a separate organizational requirement limits joint outage probability to $.01$.

1.  Compute the expected failure losses and expected net gain from the independent route. Evaluate the service limit separately.
2.  Suppose a permission directory remains shared. With probability $.015$ this cause stops both products. Model residual per-product failure probabilities as equal and conditionally independent given no directory failure, while maintaining the observed marginal $.0785$. Compute joint failure and determine feasibility.
3.  Describe physical and governance evidence for restoring a previously accepted action when this directory fails.

##### Worked comparison

Both designs have aggregate expected individual loss $2(.0785)(15,000)=2,355$. Common joint cost is $.032425(60,000)=1,945.50$, yielding $4,300.50$. Independent joint risk is $.0785^2=.00616225$ and joint cost $369.735$, yielding $2,724.735$ before $1,400$ of extra spending. Thus expected improvement after cost is $175.765$, and independence meets the requirement while the common path fails it. The joint cost in this account is additional to both individual losses. If the time for legal notification is mandatory regardless of cost, also enforce the actual role and deadline.

Under the revisited dependency, conditional residual failure is $(.0785-.015)/.985\simeq.06447$. Joint probability is $.015+.985[(.0785-.015)/.985]^2\simeq.01909$. It exceeds the ceiling and the tested regime needs a separate safe route to be admissible. Historical equal marginal rates could conceal this common dependency.

For an already accepted action, access to the case and authority to send a new operation must be scoped independently. Preserve the historic intent, authority and acceptance evidence. During recovery use a lawfully independent path or wait, and verify any held receipt before considering a safe retry under the same intent. Check that the ordinary fallback maintains access for required processes. Reestablish current grants before reconnecting sensitive services.

#### 3. An agent pilot improves evidence but creates a queue

A pilot class contains $N=2,000$ opportunities. The existing authorized route supplies complete usable evidence in $.55$ and an agent-plus-controlled-retrieval route in $.78$. Conditional evidence has the benchmark gross value $5.12$, with positive rate $.24$ in both routes. If not usable, customers receive ordinary service. The new route uses $1,700$ of additional annual resources, including model calls and independent review. The case owners can place at most 300 calls per year in this class. Assume planned expected volumes are divisible, positives are exchangeable under each route, and all calls lead to one effect.

1.  Evaluate incremental gain before and after the capacity constraint. Find the new capacity threshold for the agent to tie the original route at the stated costs.
2.  Suppose the agent can generate a second draft with a different recipient while an old draft is pending. What can be counted as an improved response? Explain why an exact approval or receipt is a constraint or evidence and has no automatic effect on $G$.
3.  Design a controlled comparison of model behavior and an independent offline test of one workflow property. Specify the economic denominators and a guardrail.

##### Worked comparison

Without capacity constraint the improvement in evidence earns $2,000(.78-.55)(5.12)=2,355.20$ before costs, hence $655.20$ net. The incumbent would place $2,000(.55)(.24)=264$ calls. The new route would place 374.4 under unconstrained divisible planning. At 300 slots it supplies just 36 more calls, each worth $5.12/.24=64/3$ dollars. Gross gain becomes $768$, or $-932$ after added cost. Tie requires at least $264+1,700/(64/3)=343.6875$ slots. Compare the cost of making this capacity available and the actual timing of calls. Random volume over short periods can change the calculation.

A candidate draft adds a result only when passed facts and workflow requirements lead to an allowed disposition. A changed artifact needs approval under its actual purpose, scope and audience, and notification or payment needs distinct authority. A workflow log that merely reports a successful model call is an inadequate measure of usable evidence or completion. A journal can substantiate the one completed effect, which enables the economic payoff when the actual outcome is supported.

For a model comparison match cases, dated evidence and user roles and isolate a prompt or provider change where possible. Record correct evidence, decisions, waiting and cost over all intended opportunities. Use adverse cases and independent adjudication, including wrong sources and ineligible requests. An offline test can verify that the same identity recovers an already committed item once after a timeout. An enforceable guardrail prohibits repeated or out-of-scope material effects in the named workspace. This fixture's verified behavior and the paired model estimate answer different questions.

#### 4. A board revisits the choice at the migration date

Use the revised parameters in [Chapter 52](#ch-transformation). At baseline capacity of 2,100, M earns $6,262.40$ each year and constrained A earns $5,070.49$. If capacity expands to 2,200, A earns $6,526.23$ per year before the capacity investment, while M remains at $6,262.40$. Assume both comply with a common service minimum and eligibility. Any capacity expansion and migration to A costs $400$ immediately, and the two future flows arrive at the ends of the next two years at $r_d=.08$. Existing sunk spending is common to the prospective choice. Existing contracts carry no other future liabilities for this exercise.

1.  Evaluate the switch to A with capacity expansion. Calculate the maximum affordable one-time cost.
2.  Suppose a later release reduces $\beta_A$ from $.08$ to $.07$ with identical rights, volume, $q=.92$ and $\alpha=.90$. At existing capacity, evaluate A before any transition cost. State which two benefits of improved specificity the comparison can distinguish.
3.  The supplier may withdraw during the horizon. Specify the continuation, permissions and verifiable-action evidence needed before proceeding.

##### Worked comparison

The annual advantage is $6,526.23-6,262.40=263.83$. At discount rate $.08$, two-year present value is about $470.48$. The $400$ switch gives about $70.48$ in incremental present value. This slight edge invites testing of capacity, forecast mix and actual costs. Initial capital no longer recoverable cannot change the continuation comparison.

Under reduced false-positive probability, positive rate becomes $.20(.90)+.80(.07)=.236$. The positive contribution becomes $.18(24)-.056(12)=3.648$. Available positive volume in the divisible plan is $10,000(.92)(.236)=2,171.2$, still above existing capacity. Average value of a used slot increases to $3.648/.236\simeq15.458$. At 2,100 slots A earns about $6,961.02$ annual net, beating M by about $698.62$ before transition. With unused capacity, removing false positives saves action spending directly. With binding capacity, it also improves which evidence class cases fill the scarce slots. Here the total number of slots used is the same. Role and effect requirements constrain whether the estimate can be realized.

Obtain observed eligible volume and timing, an independent error comparison, evidence of lawful assignments and actual completed actions, funded team deployment work and a tested recovery or exit route. Record material changes in source, model and authority. If vendor loss is a common failure with the platform or identity service, price or constrain joint loss using that model. When continuation makes assumptions about prior grants or accepted outcomes, keep their exact historic evidence and verify current rights before any replacement action.

### Model Atlas {#app-model-atlas}

Follow a linked chapter for the derivation, worked comparison and exercises. The middle column identifies the change that enables each result. The last column gives a practical question for which the result is useful.

#### Information, Decisions, and Evidence

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [1](#ch-information-value) | Individual chooses from two actions after a binary signal | Compare experiment, no signal, and perfect information. |
| [2](#ch-data-economics) | Two uses share information. The producer bears a private cost | Find funding intervals for one and two consumers. |
| [3](#ch-uncertainty) | Cases compete for a real constraint. Values are uncertain | Allocate scarce slots and change the scenario weights. |
| [4](#ch-sequential-learning) | An optional later signal has a deadline and a cost | Find the last profitable decision time. |
| [5](#ch-measurement) | A noisy operational proxy replaces a latent state or outcome | Invert a known measurement process and test portability. |
| [6](#ch-causal-evidence) | The incremental action payoff must be learned | Convert cohort evidence to comparable policy value. |
| [7](#ch-causal-transport) | Cohorts, identification, and target composition differ | Reweight effects and test overlap. |
| [8](#ch-investment) | Coverage, benefit and investment unfold over time | Separate investment and continuation decisions. |

#### Vertical Coordination and Organizational Design

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [9](#ch-decision-rights) | The local actor sees more and has different incentives | Compare central rules, delegation and review. |
| [10](#ch-process-flow) | Processing consumes time before the opportunity disappears | Value a change in service rate using actual eligible work. |
| [11](#ch-metrics) | Every level reports a different aggregation of the same population | Reconcile a dashboard reversal and a decision value. |
| [12](#ch-people) | The producer can choose costly unobserved evidence effort | Solve for a bonus and derive a budget feasibility bound. |
| [13](#ch-strategy) | Six capabilities affect one attainable policy | Compute a cross-difference and test an isolated AI pilot. |
| [14](#ch-portfolio) | Decisions share a failure cause and limited reserves | Compare independent and common causes and fund mitigation. |

#### Horizontal Collaboration and Data Management

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [15](#ch-domains) | Producers and consumers have different information and costs | Solve budget-balanced sharing given participation. |
| [16](#ch-semantics) | Identity and time alter the experiment actually received | Compute the evidence threshold under linkage errors. |
| [17](#ch-metadata) | A usable product has to be found and correctly selected | Model discovery and correct access by cohort. |
| [18](#ch-data-products) | A promised rate can be enforced only for a stated service | Distinguish product value from contract enforcement. |
| [19](#ch-decision-interfaces) | A human interface can distort actual action given a correct signal | Compute value from observed actions per signal. |
| [20](#ch-ecosystems) | An outside party can refuse, impose costs or create spillovers | Bound a viable access fee and account for an external cost. |

#### Data Engineering and Technical Layers

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [21](#ch-platforms) | Domains choose service placements and share fixed and scarce capacity | Find reuse and local autonomy thresholds. |
| [22](#ch-database-systems) | Several actors make individually defensible concurrent choices | Find when enforcing a shared limit is valuable. |
| [23](#ch-analytical-models) | The reported payoff can change when facts multiply or time moves | Compute false economic gains from a wrong join. |
| [24](#ch-virtualization) | Virtual and retained answers differ in eligibility, cost and timing | Solve the infrastructure crossover for decision value. |
| [25](#ch-integration) | Evidence can arrive early, late, duplicated or corrected | Choose a cutoff and check for double counting. |
| [26](#ch-dataops) | Operators have to pay to learn whether a release has a defect | Price false accept and false reject against a valid comparator. |
| [27](#ch-platform-economics) | The same workload has different tail performance and shared costs | Price the extra useful answers and test demand growth. |

#### Data Mesh, Governance, and Institutional Trust

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [28](#ch-data-mesh) | Central and domain ownership change quality and operating cost | Compare hub, hybrid, and mesh under comparable rights. |
| [29](#ch-mesh-adoption) | The value of a common interface rises with connected adopters | Solve a two-domain entry game and design a pilot. |
| [30](#ch-federated-governance) | Authority becomes a restriction on event and operation | Distinguish positive surplus from permissible action. |
| [31](#ch-privacy-fairness) | Groups differ in observability, payoff, or burden | Compare policies under an explicit group service condition. |
| [32](#ch-security-privacy-engineering) | Releasing a derived signal has a privacy constraint | Derive usable quality after a privacy mechanism. |
| [33](#ch-resilience) | Failures can be common and restoration can change what is knowable | Evaluate correlated interruption and tested restoration. |
| [34](#ch-sovereignty) | A supplier can withdraw service or change conditions | Find the break-even probability for independent exit. |

#### Statistical Learning, Generative AI, and Agents

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [35](#ch-statistical-learning) | Estimated probability replaces the known posterior | Compare probability models at the common payoff threshold. |
| [36](#ch-mlops) | Targets and coverage change because policy changes behavior | Bound quality as known to monitoring and contrast holdout. |
| [37](#ch-generative-ai) | Model routing changes the price and the evidence available | Select escalation using conditional value. |
| [38](#ch-knowledge-multimodal) | A sound assertion requires all dated authorized supports | Bound joint evidence coverage and price parsing improvement. |
| [39](#ch-foundation-evaluation) | Test a model-generated decision route against the actual comparator | Compare two prompts at equal cases and report a guardrail. |
| [40](#ch-agentic-systems) | A lead can commission specialist work with scoped authority | Compute incremental gain and model recipients separately. |
| [41](#ch-agent-execution) | A restart can duplicate a previously accepted action | Derive expected cost and test a reported receipt. |
| [42](#ch-ai-assurance) | Staff capacity and incentives affect error detection and correction | Allocate review where it changes expected harm. |

#### Applications and Sector Institutions

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [43](#ch-insurance) | Insurer information can change actions, payments, and participation | Price prevention and report a redistribution separately. |
| [44](#ch-industry-retail) | A stock decision is an action against an uncertain shortage | Use the common threshold to choose inventory. |
| [45](#ch-banking) | Records affect short-term funding in particular valid states | Compare protective transfers using reconciled cash. |
| [46](#ch-digital-products) | An offer can change purchase, while measurement changes visibility | Value a randomized campaign against ordinary service. |
| [47](#ch-public-services) | Access and service rights bound public allocation | Allocate optional help across measured and missing demand. |
| [48](#ch-healthcare) | Waiting, referral and capacity are service outcomes | Test a staffing change at multiple sites. |
| [49](#ch-workforce) | Measured work and team assistance shift behavior | Solve an incentive problem and price review bottlenecks. |
| [50](#ch-energy-climate) | Uncertain stress has several states and collective effects | Use the common payoff rule with more than two states. |

#### Migration, Transformation, and the Capstone

| Ch. | Change to the benchmark | Test or comparison |
|-------:|--------------------------------|--------------------------------|
| [51](#ch-migration) | A migration changes observable evidence and possible actions | Value additional parallel testing and resolve a known defect. |
| [52](#ch-transformation) | All margins change and constraints can bind together | Choose a scaled architecture and account for interactions. |

### Glossary {#app-model-glossary}

**Action policy.** A rule which maps available evidence, authority and operating conditions to actual actions or a distribution over choices.

**Comparator.** An attainable reference policy at the decision date. It can already act on some information.

**Conditional likelihood.** Probability of an observation under a given state. The posterior uses both likelihood and prior.

**Coordination cost.** Real effort used to agree, translate, reconcile or enforce activities that depend on each other.

**Decision right.** Scoped authority to make or execute a definite choice. Evidence of a previous right supports a distinct historical claim.

**Evidence.** A scoped and traceable observation or record that can support a declared assertion or authorized action.

**Experiment.** A conditional distribution of observable signals given a state in a decision model. Causal experiments also control assignment to support an effect comparison.

**Garbling.** A transformation of available signals whose conditional distribution depends on the earlier signal and has no further state information.

**Information value.** The expected increase in attainable action value with a new experiment, before acquisition and use costs unless specified.

**Incentive compatibility.** The targeted choice gives at least as much private utility as the alternatives available to the actor.

**Participation.** The proposed arrangement gives an actor at least as much utility as its credible outside option.

**Qualified or usable coverage.** Probability the stated evidence meets purpose, scope, validity and deadline requirements in the named population.

**Resource surplus.** Expected gains relative to the actual alternative after specified real costs. Transfer and affected parties are traced at the appropriate boundary.

**Semantic grain.** The unit a datum or observation represents under the product's definition, roles and time.

**Shadow price.** Marginal value of relaxing a constraint at a particular operating point, under conditions for that comparison.

**Transfer.** A reassignment of value between parties. It affects private decisions and financing and can cancel in a consolidated resource calculation.

**Verification.** Establishing a scoped claim with evidence a responsible actor can check. A regression, a causal comparison and an authoritative receipt substantiate distinct claims.

## References

:::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::: {#refs .references .csl-bib-body .hanging-indent entry-spacing="0"}
::: {#ref-aalst2016 .csl-entry}
Aalst, Wil M. P. van der. 2016. *Process Mining: Data Science in Action*. 2nd ed. Springer. <https://doi.org/10.1007/978-3-662-49851-4>.
:::

::: {#ref-akidau2015 .csl-entry}
Akidau, Tyler, Robert Bradshaw, Craig Chambers, Slava Chernyak, Rafael J. Fernández-Moctezuma, Reuven Lax, Sam McVeety, et al. 2015. "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing." *Proceedings of the VLDB Endowment* 8 (12): 1792--1803. <https://doi.org/10.14778/2824032.2824076>.
:::

::: {#ref-akidau2018 .csl-entry}
Akidau, Tyler, Slava Chernyak, and Reuven Lax. 2018. *Streaming Systems: The What, Where, When, and How of Large-Scale Data Processing*. O'Reilly Media. <https://www.oreilly.com/library/view/streaming-systems/9781491983867/>.
:::

::: {#ref-albada2025 .csl-entry}
Albada, Michael. 2025. *Building Applications with AI Agents: Designing and Implementing Multiagent Systems*. O'Reilly Media. <https://www.oreilly.com/library/view/building-applications-with/9781098176495/>.
:::

::: {#ref-ameisen2020 .csl-entry}
Ameisen, Emmanuel. 2020. *Building Machine Learning Powered Applications: Going from Idea to Product*. O'Reilly Media. <https://www.oreilly.com/library/view/building-machine-learning/9781492045106/>.
:::

::: {#ref-amershi2019 .csl-entry}
Amershi, Saleema, Dan Weld, Mihaela Vorvoreanu, Adam Fourney, Besmira Nushi, Penny Collisson, Jina Suh, et al. 2019. "Guidelines for Human-AI Interaction." *Proceedings of the 2019 CHI Conference on Human Factors in Computing Systems*. <https://doi.org/10.1145/3290605.3300233>.
:::

::: {#ref-angelopoulosbates2023 .csl-entry}
Angelopoulos, Anastasios N., and Stephen Bates. 2023. "Conformal Prediction: A Gentle Introduction." *Foundations and Trends in Machine Learning* 16 (4): 494--591. <https://doi.org/10.1561/2200000101>.
:::

::: {#ref-angristimbensrubin1996 .csl-entry}
Angrist, Joshua D., Guido W. Imbens, and Donald B. Rubin. 1996. "Identification of Causal Effects Using Instrumental Variables." *Journal of the American Statistical Association* 91 (434): 444--55. <https://doi.org/10.1080/01621459.1996.10476902>.
:::

::: {#ref-iceberg .csl-entry}
Apache Iceberg. n.d. "Apache Iceberg Table Specification." Apache Software Foundation. <https://iceberg.apache.org/spec/>.
:::

::: {#ref-armbrust2021 .csl-entry}
Armbrust, Michael, Ali Ghodsi, Reynold Xin, and Matei Zaharia. 2021. "Lakehouse: A New Generation of Open Platforms That Unify Data Warehousing and Advanced Analytics." In *Conference on Innovative Data Systems Research*. <https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf>.
:::

::: {#ref-arrow1951 .csl-entry}
Arrow, Kenneth J., Theodore Harris, and Jacob Marschak. 1951. "Optimal Inventory Policy." *Econometrica 19(3), 250--272*. <https://doi.org/10.2307/1906813>.
:::

::: {#ref-edpb2018 .csl-entry}
Article 29 Data Protection Working Party. 2018. "Guidelines on Automated Individual Decision-Making and Profiling for the Purposes of Regulation 2016/679." WP251rev.01, endorsed by the European Data Protection Board. <https://www.edpb.europa.eu/documents/guideline/automated-decision-making-and-profiling_en>.
:::

::: {#ref-atheyimbens2017 .csl-entry}
Athey, Susan, and Guido W. Imbens. 2017. "The Econometrics of Randomized Experiments." In *Handbook of Economic Field Experiments, Vol. 1*. <https://doi.org/10.1016/bs.hefe.2016.10.003>.
:::

::: {#ref-awati2023 .csl-entry}
Awati, Kailash, and Alexander Scriven. 2023. *Data Science and Analytics Strategy: An Emergent Design Approach*. Chapman & Hall/CRC. <https://doi.org/10.1201/9781003260158>.
:::

::: {#ref-bailis2015 .csl-entry}
Bailis, Peter, Alan Fekete, Michael J. Franklin, Ali Ghodsi, Joseph M. Hellerstein, and Ion Stoica. 2014. "Coordination Avoidance in Database Systems." *Proceedings of the VLDB Endowment* 8 (3): 185--96. <https://doi.org/10.14778/2735508.2735509>.
:::

::: {#ref-bansal2021 .csl-entry}
Bansal, Gagan, Tongshuang Wu, Joyce Zhou, Raymond Fok, Besmira Nushi, Ece Kamar, Marco Tulio Ribeiro, and Daniel Weld. 2021. "Does the Whole Exceed Its Parts? The Effect of AI Explanations on Complementary Team Performance." In *Proceedings of the 2021 CHI Conference on Human Factors in Computing Systems*. ACM. <https://doi.org/10.1145/3411764.3445717>.
:::

::: {#ref-bcbs239 .csl-entry}
Basel Committee on Banking Supervision. 2013. "Principles for Effective Risk Data Aggregation and Risk Reporting." BCBS 239. Bank for International Settlements. <https://www.bis.org/publications/201301-guidelines-principles-effective-risk-data-aggregation-and-risk-reporting>.
:::

::: {#ref-bcbs239followup2026 .csl-entry}
---------. 2026. "Implementation of the Principles for Effective Risk Data Aggregation and Risk Reporting (BCBS 239 Principles)." BCBS Newsletter 36. Bank for International Settlements. <https://www.bis.org/publications/implementation-principles-effective-risk-data-aggregation-and-risk-reporting-bcbs-239-principles>.
:::

::: {#ref-bellemare2023 .csl-entry}
Bellemare, Adam. 2023. *Building an Event-Driven Data Mesh: Patterns for Designing & Building Event-Driven Architectures*. O'Reilly Media. <https://www.oreilly.com/library/view/building-an-event-driven/9781098127596/>.
:::

::: {#ref-sre2016 .csl-entry}
Beyer, Betsy, Chris Jones, Jennifer Petoff, and Niall Richard Murphy, eds. 2016. *Site Reliability Engineering: How Google Runs Production Systems*. O'Reilly Media. <https://sre.google/sre-book/table-of-contents/>.
:::

::: {#ref-blackwell1953 .csl-entry}
Blackwell, David. 1953. "Equivalent Comparisons of Experiments." *Annals of Mathematical Statistics 24(2), 265--272*. <https://doi.org/10.1214/aoms/1177729032>.
:::

::: {#ref-fedsr262026 .csl-entry}
Board of Governors of the Federal Reserve System. 2026. "Revised Guidance on Model Risk Management." SR 26-2. Division of Supervision and Regulation. <https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm>.
:::

::: {#ref-fedsr26scope2026 .csl-entry}
Board of Governors of the Federal Reserve System, Federal Deposit Insurance Corporation, and Office of the Comptroller of the Currency. 2026. "Supervisory Guidance on Model Risk Management." Attachment to SR 26-2. <https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf>.
:::

::: {#ref-bode2023 .csl-entry}
Bode, Jan, Niklas Kühl, Dominik Kreuzberger, Sebastian Hirschl, and Carsten Holtmann. 2023. "Towards Avoiding the Data Mess: Industry Insights from Data Mesh Implementations." arXiv:2302.01713. <https://arxiv.org/abs/2302.01713>.
:::

::: {#ref-boehm2019 .csl-entry}
Boehm, Matthias, Arun Kumar, and Jun Yang. 2019. *Data Management in Machine Learning Systems*. Morgan & Claypool Publishers. <https://doi.org/10.2200/S00895ED1V01Y201901DTM057>.
:::

::: {#ref-boyd2004 .csl-entry}
Boyd, Stephen, and Lieven Vandenberghe. 2004. *Convex Optimization*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511804441>.
:::

::: {#ref-brynjolfssonwork2025 .csl-entry}
Brynjolfsson, Erik, Danielle Li, and Lindsey Raymond. 2025. "Generative AI at Work." *The Quarterly Journal of Economics* 140 (2): 889--942. <https://doi.org/10.1093/qje/qjae044>.
:::

::: {#ref-brynjolfssonjcurve2021 .csl-entry}
Brynjolfsson, Erik, Daniel Rock, and Chad Syverson. 2021. "The Productivity J-Curve: How Intangibles Complement General Purpose Technologies." *American Economic Journal: Macroeconomics* 13 (1): 333--72. <https://doi.org/10.1257/mac.20180386>.
:::

::: {#ref-bucinca2021 .csl-entry}
Buçinca, Zana, Maja Barbara Malaya, and Krzysztof Z. Gajos. 2021. "To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-Assisted Decision-Making." *Proceedings of the ACM on Human-Computer Interaction* 5 (CSCW1): 1--21. <https://doi.org/10.1145/3449287>.
:::

::: {#ref-callawaysantanna2021 .csl-entry}
Callaway, Brantly, and Pedro H. C. Sant'Anna. 2021. "Difference-in-Differences with Multiple Time Periods." *Journal of Econometrics* 225 (2): 200--230. <https://doi.org/10.1016/j.jeconom.2020.12.001>.
:::

::: {#ref-cdo2021 .csl-entry}
Carruthers, Caroline, and Peter Jackson. 2021. *The Chief Data Officer's Playbook*. 2nd ed. Facet Publishing. <https://doi.org/10.29085/9781783304752>.
:::

::: {#ref-coase1937 .csl-entry}
Coase, R. H. 1937. "The Nature of the Firm." *Economica* 4 (16): 386--405. <https://doi.org/10.1111/j.1468-0335.1937.tb00002.x>.
:::

::: {#ref-codd1970 .csl-entry}
Codd, E. F. 1970. "A Relational Model of Data for Large Shared Data Banks." *Communications of the ACM* 13 (6): 377--87. <https://doi.org/10.1145/362384.362685>.
:::

::: {#ref-cohen1960 .csl-entry}
Cohen, Jacob. 1960. "A Coefficient of Agreement for Nominal Scales." *Educational and Psychological Measurement* 20 (1): 37--46. <https://doi.org/10.1177/001316446002000104>.
:::

::: {#ref-damour2022 .csl-entry}
D'Amour, Alexander, Katherine Heller, Dan Moldovan, Ben Adlam, Babak Alipanahi, Alex Beutel, Christina Chen, et al. 2022. "Underspecification Presents Challenges for Credibility in Modern Machine Learning." *Journal of Machine Learning Research* 23 (226): 1--61. <https://www.jmlr.org/papers/v23/20-1335.html>.
:::

::: {#ref-damschroder2022 .csl-entry}
Damschroder, Laura J., Caitlin M. Reardon, Marilla A. Opra Widerquist, and Julie Lowery. 2022. "The Updated Consolidated Framework for Implementation Research Based on User Feedback." *Implementation Science* 17 (1): 75. <https://doi.org/10.1186/s13012-022-01245-0>.
:::

::: {#ref-datalayer2026 .csl-entry}
Data Layer Project. 2026. "DataLayer: Current Architecture, Capabilities and Observed Boundaries." Local project documentation reviewed December 7, 2026.
:::

::: {#ref-workshop2026 .csl-entry}
Data-Masterclass. 2026a. "Agentic Engineering Workshop: Participant Guide and Sessions 1--4." Published teaching repository. <https://github.com/Data-Masterclass/Agentic-Engineering-Workshop>.
:::

::: {#ref-sovereignos2026 .csl-entry}
---------. 2026b. "Sovereign Agentic OS: Project and Component Documentation." Local checkout 33212be8 and project repository. <https://github.com/Data-Masterclass/sovereign-agentic-os>.
:::

::: {#ref-dehghani2020 .csl-entry}
Dehghani, Zhamak. 2020. "Data Mesh Principles and Logical Architecture." 2020. <https://martinfowler.com/articles/data-mesh-principles.html>.
:::

::: {#ref-dehghani2022 .csl-entry}
---------. 2022. *Data Mesh: Delivering Data-Driven Value at Scale*. O'Reilly Media. <https://www.oreilly.com/library/view/data-mesh/9781492092384/>.
:::

::: {#ref-delonemclean2003 .csl-entry}
DeLone, William H., and Ephraim R. McLean. 2003. "The DeLone and McLean Model of Information Systems Success: A Ten-Year Update." *Journal of Management Information Systems* 19 (4): 9--30. <https://doi.org/10.1080/07421222.2003.11045748>.
:::

::: {#ref-dudik2011 .csl-entry}
Dudík, Miroslav, John Langford, and Lihong Li. 2011. "Doubly Robust Policy Evaluation and Learning." In *Proceedings of the 28th International Conference on Machine Learning*. <https://icml.cc/2011/papers/554_icmlpaper.pdf>.
:::

::: {#ref-dwork2006 .csl-entry}
Dwork, Cynthia, Frank McSherry, Kobbi Nissim, and Adam Smith. 2006. "Calibrating Noise to Sensitivity in Private Data Analysis." In *Theory of Cryptography*, 265--84. Springer. <https://doi.org/10.1007/11681878_14>.
:::

::: {#ref-edmondson1999 .csl-entry}
Edmondson, Amy. 1999. "Psychological Safety and Learning Behavior in Work Teams." *Administrative Science Quarterly 44(2), 350--383*. <https://doi.org/10.2307/2666999>.
:::

::: {#ref-vaneijk2024 .csl-entry}
Eijk, Tom van, Indika Kumara, Dario Di Nucci, Damian Andrew Tamburri, and Willem-Jan van den Heuvel. 2024. "Architectural Design Decisions for Self-Serve Data Platforms in Data Meshes." In *IEEE International Conference on Software Architecture*. <https://arxiv.org/abs/2402.04681>.
:::

::: {#ref-elemam2020 .csl-entry}
El Emam, Khaled, Lucy Mosquera, and Richard Hoptroff. 2020. *Practical Synthetic Data Generation: Balancing Privacy and the Broad Availability of Data*. O'Reilly Media. <https://www.oreilly.com/library/view/practical-synthetic-data/9781492072737/>.
:::

::: {#ref-edpbtransfer2021 .csl-entry}
European Data Protection Board. 2021. "Recommendations 01/2020 on Measures That Supplement Transfer Tools to Ensure Compliance with the EU Level of Protection of Personal Data." European Data Protection Board. <https://www.edpb.europa.eu/documents/recommendation/recommendations-012020-on-measures-that-supplement-transfer-tools-to_en>.
:::

::: {#ref-eiopa2025 .csl-entry}
European Insurance and Occupational Pensions Authority. 2025. "Opinion on Artificial Intelligence Governance and Risk Management." EIOPA-BoS-25/007. <https://www.eiopa.europa.eu/publications/opinion-artificial-intelligence-governance-and-risk-management_en>.
:::

::: {#ref-entsoe .csl-entry}
European Network of Transmission System Operators for Electricity. n.d. "Electricity Market Transparency." Accessed December 7, 2026. <https://www.entsoe.eu/data/transparency-platform/>.
:::

::: {#ref-eugdpr .csl-entry}
European Union. 2016. *Regulation (EU) 2016/679 (General Data Protection Regulation)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2016/679/oj>.
:::

::: {#ref-euopendata2019 .csl-entry}
---------. 2019. *Directive (EU) 2019/1024 on Open Data and the Re-Use of Public Sector Information (Recast)*. *Official Journal of the European Union*. Vol. L 172. EUR-Lex. <https://eur-lex.europa.eu/eli/dir/2019/1024/oj/eng>.
:::

::: {#ref-eudga .csl-entry}
---------. 2022a. *Regulation (EU) 2022/868 (Data Governance Act)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2022/868/oj>.
:::

::: {#ref-dora2022 .csl-entry}
---------. 2022b. *Regulation (EU) 2022/2554 on Digital Operational Resilience for the Financial Sector (DORA)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2022/2554/oj>.
:::

::: {#ref-eudataact .csl-entry}
---------. 2023. *Regulation (EU) 2023/2854 (Data Act)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2023/2854/oj>.
:::

::: {#ref-euai2024 .csl-entry}
---------. 2024. *Regulation (EU) 2024/1689 (Artificial Intelligence Act)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2024/1689>.
:::

::: {#ref-euehds .csl-entry}
---------. 2025. *Regulation (EU) 2025/327 on the European Health Data Space*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2025/327/oj>.
:::

::: {#ref-euaiomnibus2026 .csl-entry}
---------. 2026. *Regulation (EU) 2026/1744 (Digital Omnibus on AI)*. EUR-Lex. <https://eur-lex.europa.eu/eli/reg/2026/1744/oj>.
:::

::: {#ref-evans2003 .csl-entry}
Evans, Eric. 2003. *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley Professional. <https://www.informit.com/store/domain-driven-design-tackling-complexity-in-the-heart-9780321125217>.
:::

::: {#ref-fellegisunter1969 .csl-entry}
Fellegi, Ivan P., and Alan B. Sunter. 1969. "A Theory for Record Linkage." *Journal of the American Statistical Association* 64 (328): 1183--1210. <https://doi.org/10.1080/01621459.1969.10501049>.
:::

::: {#ref-focus2026 .csl-entry}
FinOps Foundation. 2025. "FinOps Open Cost and Usage Specification (FOCUS), Version 1.3." FinOps Foundation. <https://focus.finops.org/docs/specification/v1-3/>.
:::

::: {#ref-finopsunit .csl-entry}
---------. n.d. "FinOps Framework: Unit Economics." <https://www.finops.org/framework/capabilities/unit-economics/>.
:::

::: {#ref-fowlerstrangler .csl-entry}
Fowler, Martin. 2004. "Original Strangler Fig Application." June 29, 2004. <https://www.martinfowler.com/bliki/OriginalStranglerFigApplication.html>.
:::

::: {#ref-fowler2021 .csl-entry}
---------. 2021. "Bitemporal History." 2021. <https://martinfowler.com/articles/bitemporal-history.html>.
:::

::: {#ref-galbraith1974 .csl-entry}
Galbraith, Jay R. 1974. "Organization Design: An Information Processing View." *Interfaces 4(3), 28--36*. <https://doi.org/10.1287/inte.4.3.28>.
:::

::: {#ref-gardner2021 .csl-entry}
Gardner, Christopher. 2025. *The Rise of Logical Data Management: An Essential Data Strategy for Transforming Your Business in the Age of AI*. O'Reilly Media. <https://www.oreilly.com/library/view/the-rise-of/9781098176068/>.
:::

::: {#ref-gilbertlynch2002 .csl-entry}
Gilbert, Seth, and Nancy Lynch. 2002. "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services." *ACM SIGACT News* 33 (2): 51--59. <https://doi.org/10.1145/564585.564601>.
:::

::: {#ref-goldfarbtucker2019 .csl-entry}
Goldfarb, Avi, and Catherine Tucker. 2019. "Digital Economics." *Journal of Economic Literature* 57 (1): 3--43. <https://doi.org/10.1257/jel.20171452>.
:::

::: {#ref-gordon2019 .csl-entry}
Gordon, Brett R., Florian Zettelmeyer, Neha Bhargava, and Dan Chapsky. 2019. "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook." *Marketing Science* 38 (2): 193--225. <https://doi.org/10.1287/mksc.2018.1135>.
:::

::: {#ref-guo2017 .csl-entry}
Guo, Chuan, Geoff Pleiss, Yu Sun, and Kilian Q. Weinberger. 2017. "On Calibration of Modern Neural Networks." In *Proceedings of the 34th International Conference on Machine Learning*, 70:1321--30. PMLR. <https://proceedings.mlr.press/v70/guo17a.html>.
:::

::: {#ref-hallsworth2015 .csl-entry}
Hallsworth, Michael, Dan Berry, Michael Sanders, Anna Sallis, Dominic King, Ivo Vlaev, and Ara Darzi. 2015. "Stating Appointment Costs in SMS Reminders Reduces Missed Hospital Appointments: Findings from Two Randomised Controlled Trials." *PLOS ONE 10(9), E0137306*. <https://doi.org/10.1371/journal.pone.0137306>.
:::

::: {#ref-hayek1945 .csl-entry}
Hayek, F. A. 1945. "The Use of Knowledge in Society." *American Economic Review* 35 (4): 519--30. <https://www.aeaweb.org/aer/top20/35.4.519-530.pdf>.
:::

::: {#ref-hl7fhirr5 .csl-entry}
Health Level Seven International. 2023. "FHIR Release 5, Section 6.3: Resource Provenance." <https://hl7.org/fhir/R5/provenance.html>.
:::

::: {#ref-hebborn2026guide .csl-entry}
Hebborn, Mariana, Heiko Beier, and Jan-Hendrik Weinert. 2026. *How to Become a Data-Driven Organization: A Practical Step-by-Step Guide*. Author's reading copy. <https://janweinert.com/#books>.
:::

::: {#ref-hernanrobins2020 .csl-entry}
Hernán, Miguel A., and James M. Robins. 2020. *Causal Inference: What If*. Chapman & Hall/CRC. <https://miguelhernan.org/whatifbook>.
:::

::: {#ref-hirshleifer1971 .csl-entry}
Hirshleifer, Jack. 1971. "The Private and Social Value of Information and the Reward to Inventive Activity." *American Economic Review 61(4), 561--574*. <https://people.duke.edu/~qc2/BA532/1971%20AER%20Hirshleifer.pdf>.
:::

::: {#ref-holmstrommilgrom1991 .csl-entry}
Holmström, Bengt, and Paul Milgrom. 1991. "Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design." *Journal of Law, Economics, & Organization 7, 24--52*. <https://web.stanford.edu/~milgrom/publishedarticles/Multitask%20Principal%20Agent.pdf>.
:::

::: {#ref-howard1966 .csl-entry}
Howard, Ronald A. 1966. "Information Value Theory." *IEEE Transactions on Systems Science and Cybernetics 2(1), 22--26*. <https://ieeexplore.ieee.org/document/4082064>.
:::

::: {#ref-huyen2025 .csl-entry}
Huyen, Chip. 2024. *AI Engineering: Building Applications with Foundation Models*. O'Reilly Media. <https://www.oreilly.com/library/view/ai-engineering/9781098166298/>.
:::

::: {#ref-hyndman2021 .csl-entry}
Hyndman, Rob J., and George Athanasopoulos. 2021. *Forecasting: Principles and Practice*. 3rd ed. OTexts. <https://otexts.com/fpp3/>.
:::

::: {#ref-iia2024 .csl-entry}
Institute of Internal Auditors. 2024. "The IIA's Three Lines Model: An Update of the Three Lines of Defense." Position paper, 2024 update. <https://www.theiia.org/en/content/position-papers/2020/the-iias-three-lines-model-an-update-of-the-three-lines-of-defense/>.
:::

::: {#ref-ipcc2022 .csl-entry}
Intergovernmental Panel on Climate Change. 2022. *Climate Change 2022: Impacts, Adaptation and Vulnerability*. Cambridge University Press. <https://doi.org/10.1017/9781009325844>.
:::

::: {#ref-sci2024 .csl-entry}
ISO, and IEC. 2024. "Information Technology --- Software Carbon Intensity (SCI) Specification." ISO/IEC 21031:2024. International Organization for Standardization. <https://www.iso.org/standard/86612.html>.
:::

::: {#ref-james2023 .csl-entry}
James, Gareth, Daniela Witten, Trevor Hastie, Robert Tibshirani, and Jonathan Taylor. 2023. *An Introduction to Statistical Learning: With Applications in Python*. Springer. <https://doi.org/10.1007/978-3-031-38747-0>.
:::

::: {#ref-jensenmeckling1992 .csl-entry}
Jensen, Michael C., and William H. Meckling. 1992. "Specific and General Knowledge, and Organizational Structure." In *Contract Economics*. <https://doi.org/10.2139/ssrn.6658>.
:::

::: {#ref-johari2017 .csl-entry}
Johari, Ramesh, Pete Koomen, Leonid Pekelis, and David Walsh. 2017. "Peeking at A/B Tests: Why It Matters, and What to Do About It." In *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 1517--25. ACM. <https://doi.org/10.1145/3097983.3097992>.
:::

::: {#ref-jonescontracts2023 .csl-entry}
Jones, Andrew. 2023. *Driving Data Quality with Data Contracts*. Packt Publishing. <https://www.oreilly.com/library/view/driving-data-quality/9781837635009/>.
:::

::: {#ref-jonespitfalls2019 .csl-entry}
Jones, Ben. 2019. *Avoiding Data Pitfalls: How to Steer Clear of Common Blunders When Working with Data and Presenting Analysis and Visualizations*. Wiley. <https://doi.org/10.1002/9781119278207>.
:::

::: {#ref-jonestonetti2020 .csl-entry}
Jones, Charles I., and Christopher Tonetti. 2020. "Nonrivalry and the Economics of Data." *American Economic Review 110(9), 2819--2858*. <https://doi.org/10.1257/aer.20191330>.
:::

::: {#ref-khononov2021 .csl-entry}
Khononov, Vlad. 2021. *Learning Domain-Driven Design: Aligning Software Architecture and Business Strategy*. O'Reilly Media. <https://www.oreilly.com/library/view/learning-domain-driven-design/9781098100124/>.
:::

::: {#ref-kimballross2013 .csl-entry}
Kimball, Ralph, and Margy Ross. 2013. *The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling*. 3rd ed., Wiley. <https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/books/data-warehouse-dw-toolkit/>.
:::

::: {#ref-kitagawa1955 .csl-entry}
Kitagawa, Evelyn M. 1955. "Components of a Difference Between Two Rates." *Journal of the American Statistical Association* 50 (272): 1168--94. <https://doi.org/10.1080/01621459.1955.10501299>.
:::

::: {#ref-kleppmannriccomini2026 .csl-entry}
Kleppmann, Martin, and Chris Riccomini. 2026. *Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems*. 2nd ed. O'Reilly Media. <https://www.oreilly.com/library/view/designing-data-intensive-applications/9781098119058/>.
:::

::: {#ref-kohavi2020 .csl-entry}
Kohavi, Ron, Diane Tang, and Ya Xu. 2020. *Trustworthy Online Controlled Experiments: A Practical Guide to A/B Testing*. Cambridge University Press. <https://doi.org/10.1017/9781108653985>.
:::

::: {#ref-lakkaraju2017 .csl-entry}
Lakkaraju, Himabindu, Jon Kleinberg, Jure Leskovec, Jens Ludwig, and Sendhil Mullainathan. 2017. "The Selective Labels Problem: Evaluating Algorithmic Predictions in the Presence of Unobservables." In *Proceedings of ACM KDD*. <https://doi.org/10.1145/3097983.3098066>.
:::

::: {#ref-langgraphdurable .csl-entry}
LangChain. n.d. "LangGraph Documentation: Durable Execution and Persistence." <https://docs.langchain.com/oss/python/langgraph/durable-execution>.
:::

::: {#ref-lazear2000 .csl-entry}
Lazear, Edward P. 2000. "Performance Pay and Productivity." *American Economic Review* 90 (5): 1346--61. <https://doi.org/10.1257/aer.90.5.1346>.
:::

::: {#ref-lee2010 .csl-entry}
Lee, David S., and Thomas Lemieux. 2010. "Regression Discontinuity Designs in Economics." *Journal of Economic Literature* 48 (2): 281--355. <https://doi.org/10.1257/jel.48.2.281>.
:::

::: {#ref-bullwhip1997 .csl-entry}
Lee, Hau L., V. Padmanabhan, and Seungjin Whang. 1997. "Information Distortion in a Supply Chain: The Bullwhip Effect." *Management Science* 43 (4): 546--58. <https://doi.org/10.1287/mnsc.43.4.546>.
:::

::: {#ref-lewis2020 .csl-entry}
Lewis, Patrick, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, et al. 2020. "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks." In *Advances in Neural Information Processing Systems 33*, 9459--74. <https://papers.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html>.
:::

::: {#ref-liang2022 .csl-entry}
Liang, Percy, Rishi Bommasani, Tony Lee, Dimitris Tsipras, Dilara Soylu, Michihiro Yasunaga, Yian Zhang, et al. 2023. "Holistic Evaluation of Language Models." *Transactions on Machine Learning Research*. <https://openreview.net/forum?id=iO4LZibEqW>.
:::

::: {#ref-linstedt2015 .csl-entry}
Linstedt, Daniel, and Michael Olschimke. 2015. *Building a Scalable Data Warehouse with Data Vault 2.0*. Morgan Kaufmann. <https://www.educate.elsevier.com/book/details/9780128025109>.
:::

::: {#ref-little1961 .csl-entry}
Little, John D. C. 1961. "A Proof for the Queuing Formula: L = λW." *Operations Research* 9 (3): 383--87. <https://doi.org/10.1287/opre.9.3.383>.
:::

::: {#ref-liu2024 .csl-entry}
Liu, Nelson F., Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, and Percy Liang. 2024. "Lost in the Middle: How Language Models Use Long Contexts." *Transactions of the Association for Computational Linguistics* 12: 157--73. <https://doi.org/10.1162/tacl_a_00638>.
:::

::: {#ref-queuecourse .csl-entry}
Massachusetts Institute of Technology. 2004. "Basic Queueing Theory." Course notes for 15.763/1.269/ESD.269. MIT OpenCourseWare. <https://ocw.mit.edu/courses/15-763j-manufacturing-system-and-supply-chain-design-spring-2005/22f4805864deb06eee85acc1601463ba_queueing_note.pdf>.
:::

::: {#ref-mcmahan2017 .csl-entry}
McMahan, H. Brendan, Eider Moore, Daniel Ramage, Seth Hampson, and Blaise Agüera y Arcas. 2017. "Communication-Efficient Learning of Deep Networks from Decentralized Data." In *Proceedings of the 20th International Conference on Artificial Intelligence and Statistics*, 54:1273--82. PMLR. <https://proceedings.mlr.press/v54/mcmahan17a.html>.
:::

::: {#ref-mcp2025 .csl-entry}
Model Context Protocol. 2025. "Model Context Protocol Specification, Revision 2025-11-25." 2025. <https://modelcontextprotocol.io/specification/2025-11-25>.
:::

::: {#ref-nistagentid2026 .csl-entry}
National Cybersecurity Center of Excellence. 2026. "Accelerating the Adoption of Software and Artificial Intelligence Agent Identity and Authorization." Concept paper. National Institute of Standards and Technology. <https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd>.
:::

::: {#ref-nistcontingency2010 .csl-entry}
National Institute of Standards and Technology. 2010. "Contingency Planning Guide for Federal Information Systems." NIST SP 800-34 Rev. 1. <https://doi.org/10.6028/NIST.SP.800-34r1>.
:::

::: {#ref-nistgenai2024 .csl-entry}
---------. 2024. "Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile." NIST AI 600-1. <https://doi.org/10.6028/NIST.AI.600-1>.
:::

::: {#ref-nistdp2025 .csl-entry}
Near, Joseph, David Darais, Naomi Lefkovitz, and Gary Howarth. 2025. "Guidelines for Evaluating Differential Privacy Guarantees." NIST SP 800-226. National Institute of Standards and Technology. <https://doi.org/10.6028/NIST.SP.800-226>.
:::

::: {#ref-nistincident2025 .csl-entry}
Nelson, Alexander, Sanjay Rekhi, Murugiah Souppaya, and Karen Scarfone. 2025. "Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile." NIST SP 800-61 Rev. 3. National Institute of Standards and Technology. <https://doi.org/10.6028/NIST.SP.800-61r3>.
:::

::: {#ref-noyzhang2023 .csl-entry}
Noy, Shakked, and Whitney Zhang. 2023. "Experimental Evidence on the Productivity Effects of Generative Artificial Intelligence." *Science* 381 (6654): 187--92. <https://doi.org/10.1126/science.adh2586>.
:::

::: {#ref-obermeyer2019 .csl-entry}
Obermeyer, Ziad, Brian Powers, Christine Vogeli, and Sendhil Mullainathan. 2019. "Dissecting Racial Bias in an Algorithm Used to Manage the Health of Populations." *Science 366(6464), 447--453*. <https://doi.org/10.1126/science.aax2342>.
:::

::: {#ref-olesen2023 .csl-entry}
Olesen-Bagneux, Ole. 2023. *The Enterprise Data Catalog: Improve Data Discovery, Ensure Data Governance, and Enable Innovation*. O'Reilly Media. <https://www.oreilly.com/library/view/the-enterprise-data/9781492098706/>.
:::

::: {#ref-raft2014 .csl-entry}
Ongaro, Diego, and John Ousterhout. 2014. "In Search of an Understandable Consensus Algorithm." In *2014 USENIX Annual Technical Conference*, 305--19. USENIX Association. <https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro>.
:::

::: {#ref-ogcstac .csl-entry}
Open Geospatial Consortium. 2025. "SpatioTemporal Asset Catalog (STAC) Community Standard." OGC 25-004. <https://docs.ogc.org/cs/25-004/25-004.html>.
:::

::: {#ref-odf2026 .csl-entry}
OpenDataFabric Project. 2026. "OpenDataFabric: Observation History and Governed SQL Products." Local proof-of-concept documentation, b529c90.
:::

::: {#ref-opentelemetry .csl-entry}
OpenTelemetry. n.d. "What Is OpenTelemetry?" Cloud Native Computing Foundation. <https://opentelemetry.io/docs/what-is-opentelemetry/>.
:::

::: {#ref-ostrom1990 .csl-entry}
Ostrom, Elinor. 1990. *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press. <https://doi.org/10.1017/CBO9780511807763>.
:::

::: {#ref-pearl2009 .csl-entry}
Pearl, Judea. 2009. *Causality: Models, Reasoning, and Inference*. 2nd ed. Cambridge University Press. <https://doi.org/10.1017/CBO9780511803161>.
:::

::: {#ref-perdomo2020 .csl-entry}
Perdomo, Juan, Tijana Zrnic, Celestine Mendler-Dünner, and Moritz Hardt. 2020. "Performative Prediction." In *Proceedings of the 37th International Conference on Machine Learning*, 119:7599--609. PMLR. <https://proceedings.mlr.press/v119/perdomo20a.html>.
:::

::: {#ref-perrinbroda2024 .csl-entry}
Perrin, Jean-Georges, and Eric Broda. 2024. *Implementing Data Mesh: Design, Build, and Implement Data Contracts, Data Products, and Data Mesh*. O'Reilly Media. <https://www.oreilly.com/library/view/implementing-data-mesh/9781098156213/>.
:::

::: {#ref-reimers2019 .csl-entry}
Reimers, Nils, and Iryna Gurevych. 2019. "Sentence-BERT: Sentence Embeddings Using Siamese BERT-Networks." In *Proceedings of the 2019 Conference on Empirical Methods in Natural Language Processing and the 9th International Joint Conference on Natural Language Processing*, 3982--92. Association for Computational Linguistics. <https://doi.org/10.18653/v1/D19-1410>.
:::

::: {#ref-reishousley2022 .csl-entry}
Reis, Joe, and Matt Housley. 2022. *Fundamentals of Data Engineering: Plan and Build Robust Data Systems*. O'Reilly Media. <https://www.oreilly.com/library/view/fundamentals-of-data/9781098108298/>.
:::

::: {#ref-ribeiro2020 .csl-entry}
Ribeiro, Marco Tulio, Tongshuang Wu, Carlos Guestrin, and Sameer Singh. 2020. "Beyond Accuracy: Behavioral Testing of NLP Models with CheckList." In *Proceedings of the 58th Annual Meeting of the Association for Computational Linguistics*, 4902--12. Association for Computational Linguistics. <https://doi.org/10.18653/v1/2020.acl-main.442>.
:::

::: {#ref-robertson2009 .csl-entry}
Robertson, Stephen, and Hugo Zaragoza. 2009. "The Probabilistic Relevance Framework: BM25 and Beyond." *Foundations and Trends in Information Retrieval* 3 (4): 333--89. <https://doi.org/10.1561/1500000019>.
:::

::: {#ref-nistzerotrust2020 .csl-entry}
Rose, Scott, Oliver Borchert, Stu Mitchell, and Sean Connelly. 2020. "Zero Trust Architecture." NIST SP 800-207. National Institute of Standards and Technology. <https://doi.org/10.6028/NIST.SP.800-207>.
:::

::: {#ref-rubin1976 .csl-entry}
Rubin, Donald B. 1976. "Inference and Missing Data." *Biometrika 63(3), 581--592*. <https://doi.org/10.1093/biomet/63.3.581>.
:::

::: {#ref-anthropicagents2024 .csl-entry}
Schluntz, Erik, and Barry Zhang. 2024. "Building Effective AI Agents." Anthropic. December 19, 2024. <https://www.anthropic.com/research/building-effective-agents>.
:::

::: {#ref-sculley2015 .csl-entry}
Sculley, D., Gary Holt, Daniel Golovin, Eugene Davydov, Todd Phillips, Dietmar Ebner, Vinay Chaudhary, Michael Young, Jean-François Crespo, and Dan Dennison. 2015. "Hidden Technical Debt in Machine Learning Systems." In *Advances in Neural Information Processing Systems 28*. <https://proceedings.neurips.cc/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html>.
:::

::: {#ref-serra2024 .csl-entry}
Serra, James. 2024. *Deciphering Data Architectures: Choosing Between a Modern Data Warehouse, Data Fabric, Data Lakehouse, and Data Mesh*. O'Reilly Media. <https://www.oreilly.com/library/view/deciphering-data-architectures/9781098150754/>.
:::

::: {#ref-teamtopologies2019 .csl-entry}
Skelton, Matthew, and Manuel Pais. 2019. *Team Topologies: Organizing Business and Technology Teams for Fast Flow*. IT Revolution. <https://teamtopologies.com/news-blogs-newsletters/2019/09/17/team-topologies-book-published-paperback-ebook-audiobook>.
:::

::: {#ref-southekal2020 .csl-entry}
Southekal, Prashanth H. 2023. *Data Quality: Empowering Businesses with Analytics and AI*. Wiley. <https://doi.org/10.1002/9781394320547>.
:::

::: {#ref-strengholt2023 .csl-entry}
Strengholt, Piethein. 2023. *Data Management at Scale: Modern Data Architecture with Data Mesh and Data Fabric*. 2nd ed. O'Reilly Media. <https://www.oreilly.com/library/view/data-management-at/9781098138851/>.
:::

::: {#ref-nistai2023 .csl-entry}
Tabassi, Elham. 2023. "Artificial Intelligence Risk Management Framework (AI RMF 1.0)." NIST AI 100-1. <https://doi.org/10.6028/NIST.AI.100-1>.
:::

::: {#ref-tirole2006 .csl-entry}
Tirole, Jean. 2006. *The Theory of Corporate Finance*. Princeton University Press. <https://press.princeton.edu/books/hardcover/9780691125565/the-theory-of-corporate-finance>.
:::

::: {#ref-trewin2021 .csl-entry}
Trewin, Simon. 2022. *The DataOps Revolution: Delivering the Data-Driven Enterprise*. CRC Press. <https://www.routledge.com/The-DataOps-Revolution-Delivering-the-Data-Driven-Enterprise/Trewin/p/book/9781032062969>.
:::

::: {#ref-trist1951 .csl-entry}
Trist, E. L., and K. W. Bamforth. 1951. "Some Social and Psychological Consequences of the Longwall Method of Coal-Getting." *Human Relations* 4 (1): 3--38. <https://doi.org/10.1177/001872675100400101>.
:::

::: {#ref-uttamchandani2020 .csl-entry}
Uttamchandani, Sandeep. 2020. *The Self-Service Data Roadmap: Democratize Data and Reduce Time to Insight*. O'Reilly Media. <https://www.oreilly.com/library/view/the-self-service-data/9781492075240/>.
:::

::: {#ref-vaccaro2024 .csl-entry}
Vaccaro, Michelle, Abdullah Almaatouq, and Thomas W. Malone. 2024. "When Combinations of Humans and AI Are Useful: A Systematic Review and Meta-Analysis." *Nature Human Behaviour* 8 (12): 2293--303. <https://doi.org/10.1038/s41562-024-02024-1>.
:::

::: {#ref-vaswani2017 .csl-entry}
Vaswani, Ashish, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, and Illia Polosukhin. 2017. "Attention Is All You Need." In *Advances in Neural Information Processing Systems 30*, 5998--6008. <https://papers.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html>.
:::

::: {#ref-wald1945 .csl-entry}
Wald, Abraham. 1945. "Sequential Tests of Statistical Hypotheses." *The Annals of Mathematical Statistics* 16 (2): 117--86. <https://doi.org/10.1214/aoms/1177731118>.
:::

::: {#ref-wangstrong1996 .csl-entry}
Wang, Richard Y., and Diane M. Strong. 1996. "Beyond Accuracy: What Data Quality Means to Data Consumers." *Journal of Management Information Systems 12(4), 5--33*. <https://doi.org/10.1080/07421222.1996.11518099>.
:::

::: {#ref-weinertinsurance2026 .csl-entry}
Weinert, Jan-Hendrik. 2026. *The Theory of Insurance: Risk Sharing, Contracts, and Credible Protection*. Revised December 2026 edition. <https://github.com/JanWein/the-theory-of-insurance>.
:::

::: {#ref-w3cskos .csl-entry}
World Wide Web Consortium. 2009. "SKOS Simple Knowledge Organization System Reference." W3C Recommendation. <https://www.w3.org/TR/skos-reference/>.
:::

::: {#ref-w3cprov .csl-entry}
---------. 2013. "PROV-O: The PROV Ontology." W3C Recommendation. <https://www.w3.org/TR/prov-o/>.
:::

::: {#ref-w3cshacl2017 .csl-entry}
---------. 2017. "Shapes Constraint Language (SHACL)." W3C Recommendation. <https://www.w3.org/TR/2017/REC-shacl-20170720/>.
:::

::: {#ref-w3cdcat .csl-entry}
---------. 2024a. "Data Catalog Vocabulary (DCAT), Version 3." W3C Recommendation. <https://www.w3.org/TR/vocab-dcat-3/>.
:::

::: {#ref-w3cwcag22 .csl-entry}
---------. 2024b. "Web Content Accessibility Guidelines (WCAG) 2.2." W3C Recommendation. <https://www.w3.org/TR/2024/REC-WCAG22-20241212/>.
:::

::: {#ref-mtbench2023 .csl-entry}
Zheng, Lianmin, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, et al. 2023. "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena." In *Advances in Neural Information Processing Systems 36*. <https://doi.org/10.52202/075280-2020>.
:::
::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::::
