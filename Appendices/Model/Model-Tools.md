# Notation and Derivations {#app-model-tools}

Keep the same time, eligible population and attainable counterfactual when comparing two designs. Different values of a parameter in a worked variation describe a different assumption or scope. The benchmark is a fictional example calibrated for teaching.

## The common quantities

| Symbol | Use |
|----------------------|---------------------------------------------------|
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

## Joint contributions and missing observations

With $[x]^+=\max(x,0)$ and unrestricted actions for every observation,
$$
g(s)=p\ell_1(s)(V-c)-(1-p)\ell_0(s)c,\quad
G^*=\sum_s[g(s)]^+,\qquad
W=N(G-G_0)-K.
$$
This follows by conditioning the payoff $a(V\theta-c)$ on $s$ and comparing feasible choices separately. If taking the action always uses a scarce slot, it can have a larger opportunity cost. If the two feasible actions change resource for other cases, the optimization needs those interactions.

When $q$ is independent of underlying type and the nominal draw and unavailable cases take the comparison route, $G-G_0=q(G_{\rm good}-G_0)$. When $q_\theta$ depends on type but not the observed draw conditional on type, replace $\ell_\theta(s)$ by $q_\theta\ell_\theta(s)$ for ordinary observations and add $\Pr(\varnothing\mid\theta)=1-q_\theta$. Reapply the authority rule on absence. When a bad return can change behavior, include its consequences explicitly instead of treating it as ordinary fallback.

The basic comparative statics in the region of calling only on positives are
$$
\frac{\partial g(+)}{\partial\alpha}=p(V-c),\qquad
\frac{\partial g(+)}{\partial\beta}=-(1-p)c .
$$
They hold at fixed values of the other parameters. At a boundary, reoptimize. Under a randomized interface $\pi(s)$ giving actual-call probability, $G=\sum_s\pi(s)g(s)$ when within-class call selection is independent of state. Otherwise include the factors that select within the observation.

## Working with more than two states and with scarce resources

Let $D(a,\theta)$ be any signed incremental outcome payoff, where the base action's value is defined consistently. With finite sets and no coupling across cases, choose $\pi(s)$ to maximize $\mathbb E[D(a,\theta)\mid s]$ over $\mathcal A_\Gamma(s)$. Portfolio and shared-capacity problems can couple states or cohorts, including when a plausible adverse outcome must satisfy a maximum cost. Use explicit constraints before optimizing expected benefit.

For unit-sized slots, with all candidates known and no interactions, exchanging a selected candidate with a higher-value feasible unselected candidate improves the objective. This proves the positive ordering result in Chapter 3. With divisible and unequal time, the relaxation chooses positive $v_i-mh_i$ for a clearing shadow price $m$. Use feasible integer allocations when decisions are indivisible. Under random short-period demand the expected number served at capacity $B$ is $\mathbb E[\min(B,D)]$. Since this minimum is concave in $D$, it is at most $\min(B,\mathbb E D)$. The capstone's planning calculations explicitly use divisible mean volumes.

## Contracting, identification and review

Where a participant can choose effort, compute their payoff and test every contemplated deviation. In the two-effort model high effort wins when
$$
(\eta_1-\eta_0)b_i\ge d_i-[B_i(1)-B_i(0)],\qquad U_i(1)\ge\bar U_i .
$$
A pass payment must be verifiable at agreed scope. Include cash limits and administrative costs. Summing participant payoffs cancels transfers among included parties, but not lost time and other resources. A third party outside the arrangement may have a separate benefit, burden or independent right.

For randomized complete outcomes $Y$ with good observation, effects on expected money or workload use the observed difference under the actual comparison and known cost of a marginal event. Changes in user group or treated fraction can make reweighting necessary. For paired simulated policy differences, use per-case $d_i$ and its sample standard deviation over the actual sampling units. Fixed outputs can establish whether a controller enforced the expected transition. Estimating behavior of a language model in service requires its own suitable evidence.

## Design worksheet

Name the eligible unit, action deadline, evidence, feasible acts and comparator. Give the proposed changes to $g(s)$, $q$, funding and effort. Calculate expected gain, identify any binding service or authority limits, and specify a test that could reverse the choice.
