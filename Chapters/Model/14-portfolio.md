# Portfolio Choice, Risk, and Independent Assurance {#ch-portfolio}

Two products share infrastructure and contribute separate decision gains. Ordinary monitoring estimates each product's risk of failure. The board may also have an obligation to retain adequate service during a common outage. Keep the limits on simultaneous failures in the choice of $\Gamma$.

## Joint outcomes change portfolio choice

Let a common disruption occur with probability $\lambda_c$. Conditional on its absence, each of two routes fails independently with probabilities $f_1,f_2$. With $D_i$ the failure indicator,
$$
\Pr(D_i=1)=\lambda_c+(1-\lambda_c)f_i,\quad
\Pr(D_1=D_2=1)=\lambda_c+(1-\lambda_c)f_1f_2.
$$
The second equality partitions the sample space by common cause. It equals the product of marginals only under particular circumstances. Expected additive lost value $\sum_i D_i B_i$ uses only each marginal, where $B_i$ is lost decision value if the route fails. A joint loss for having neither independent means of service uses the joint probability. Shared dependencies can also make nominal diversification ineffective.

Take $\lambda_c=.03,f_i=.05$. Marginal failure is $.0785$ and joint failure $.032425$. An alternative uses independent routes with the same marginals, producing joint failure $.00616225$. If joint failure triggers a real incremental disruption cost of $60,000$ beyond individual lost volume, reducing it is worth $(.032425-.00616225)(60,000)\simeq1,576$ per comparable period. If the independent route costs $1,200$ more, the added expected net gain is about $376$. If the organization's maximum joint risk is 1%, the common route is infeasible even when the dollar premium is greater. Independent tests should examine whether both routes rely on one metadata, grant, or runtime service. [@iia2024; @nistcontingency2010]

## The evidence for a board decision

An enterprise sees investments with overlapping users, registries and control paths. Sum real costs and measurable benefits at the correct organizational boundary, then evaluate portfolio constraints. A local success payment $T_i$ can implement action while remaining an internal transfer. A common control team uses finite time. Even with additive expected value, indivisible investments, correlated resource use, and limits on losses can couple decisions.

Worked comparison. Independent reviewer time can cover a new pilot costing $1,000$ to evaluate. The approval assumes independent failure. A targeted test reveals both designs depend on one exclusive access service, so risk now exceeds 1%. A narrowly scoped redundant identity path can become an alternative if it satisfies the entitlement and evidence requirements. Re-estimate its joint risk under matched disrupted conditions. Checking each route only in its normal case leaves the common-cause claim unidentified.

## Exercises

**14.1.** Let $\lambda_c=.02,f_1=.04,f_2=.10$. Compute both marginal failure probabilities, true joint failure and the independent estimate using the marginals.

**14.2.** Under the original comparison, how high must the incremental joint loss be for independence to justify $2,000$ of added cost on expected value? Revisit when joint failure must not exceed 1%.

**14.3.** Two contractually independent providers use the same permission directory and model. Explain why the organization might rationally finance a standby evidence path even if the historical expected additive loss appears equal. Give one independence test.
