# Security, Privacy Engineering, and Controlled Sharing {#ch-security-privacy-engineering}

Narrow computation can permit legitimate use of an aggregate or a randomized response. It can also reduce the actionability of evidence. The feasible set now restricts release methods as well as the action that consumes a release. This chapter analyzes a small privacy mechanism and prices its information loss within the common model. [@nistdp2025; @eugdpr]

## Randomized response and evidence value

Let an analyst see a randomized version of a binary datum $S$. With probability $t\ge1/2$ it reports $S$, and otherwise the opposite. For either possible output, the larger probability divided by the smaller across the two input values is $t/(1-t)$. Thus for a fixed participation slot this one-shot local mechanism protects the binary input with pure privacy parameter $\varepsilon_{\rm DP}=\log[t/(1-t)]$ for $t<1$. This claim concerns the stated mechanism and unit. Publishing identities, participation or correlated records requires its own analysis. Repeated releases can consume a privacy budget. [@dwork2006; @nistdp2025]

Suppose the input is the benchmark signal. Its processed likelihoods are
$$
\alpha'=t\alpha+(1-t)(1-\alpha),\quad
\beta'=t\beta+(1-t)(1-\beta).
$$
At $t=.80$, $\alpha'=.68$ and $\beta'=.26$. With the usual $p,V,c$ the positive masses $.136,.208$ give $g'(+)=.136(38)-.208(12)=2.672$. The negative contribution is $-4.672$. The original benchmark earned $5.12$, so the simplified privacy-preserving observation loses $2.448$ of gross action value per eligible opportunity. Lack of right to use the original marks it infeasible regardless of this amount. A lawful purpose-limited compute service that need not release individual rows can be a third option.

While the rule calls only on processed positives, $g'(+)=12.24t-7.12$. With total data cost of $2$ per opportunity the allowable minimum is $t\ge9.12/12.24$. If the maximum privacy budget is $\varepsilon_{\rm DP}=1$, then $t\le e/(1+e)\simeq.73106$, below the minimum. Under the assumed unit and mechanism, the aggregate release could still serve a different decision with lower cost or different payoff. The two constraints clearly identify why the particular use fails.

## Other protective mechanisms

Scoped identity and current authorization can define where inspection and export are allowed. A restored backup can reintroduce a revoked or erased record, so test current restrictions before serving it. Synthetic test data can verify workflow and interface behavior. Source-derived models can preserve attributes or patterns, so evaluate utility and disclosure under the actual release construction. Federated learning moves computation and updates across locations, with separate questions about what can be inferred from outputs and who may operate on them. Price the relevant utility in the actual decision, and test protection in the declared scope. [@nistzerotrust2020; @mcmahan2017; @elemam2020]

## Exercises

**32.1.** For $t=.75$ compute $\alpha',\beta',g'(+)$ and $\varepsilon_{\rm DP}$. Evaluate the signal at $K/N=2$.

**32.2.** If the privacy cap allows only $t=.70$ and the action scope and conditional values stay fixed, what is the most Ufer can spend per eligible case on this route using ordinary handling as comparator?

**32.3.** Design an authorized check for a restored evidence store after a partner grant and several retention periods expired. Distinguish preserved historical evidence from current permission.
