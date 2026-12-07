# Business Intelligence, Interfaces, and Adoption {#ch-decision-interfaces}

A reliable product supplies $+$ and $-$ through a screen. Whether the user calls still depends on interpretation, workload and authority. Let $u=\Pr(a=1\mid S=+)$ and $v=\Pr(a=1\mid S=-)$ in a given interface, when the evidence is usable. Suppose action propensity within a displayed class is independent of underlying type. Then

$$
G=q[u\,g(+)+v\,g(-)]
\quad\text{with ordinary fallback.}
$$

The formula follows by conditioning on the displayed class and expanding expected payoff. If the screen gives further relevant information, break the class into smaller cells. The observed adoption rate $u\Pr(+)+v\Pr(-)$ does not identify decision value without the class and consequence information. [@delonemclean2003; @amershi2019]

## Worked comparison

The original interface gives $u=.60,v=.05$. The second gives $u=.80,v=.08$. With the Ufer likelihoods and common complete coverage, gross values are $.60(5.12)+.05(-7.12)=2.716$ and $.80(5.12)+.08(-7.12)=3.5264$. The new interface produces an extra $.8104$ per eligible case when usable. At annual $N=10,000,q=.90$ with state-independent coverage, the gain is $7,293.60$. At $7,000$ extra operating cost the net increase is $293.60$. Quality of interpretation has distinguishable losses. Increasing $u$ by one percentage point earns $.0512$ per usable opportunity, while increasing $v$ by one percentage point costs $.0712$. If the only verified design change were more attempts under both labels, one could derive a maximum affordable increase in $v$ rather than equating all use with adoption value.

A controlled field comparison tracks eligible exposure, comprehension, permitted action and outcomes. Appropriate access, visual hierarchy, accessible equivalent information, and views of uncertainty support valid interpretation. Check who can see and correct the evidence and what happens outside the normal display. A task study with healthy users and simple examples can miss late inputs, language, connectivity and workload in actual use. [@w3cwcag22; @kohavi2020]

## Exercises

**19.1.** Compare a design raising $u$ by $.15$ and $v$ by $.10$ at $q=1$. Compute the resulting gross increment irrespective of their starting levels, provided probabilities remain admissible.

**19.2.** With $q=.80,N=10,000$, a screen costs $5,000$ more per year and raises $u$ by $.20$. Find the largest increase in $v$ it can absorb on economic grounds.

**19.3.** The new interface has more clicks and a lower approved-call volume. Explain why this evidence is inconclusive and design a test so a service owner can estimate the terms in the value formula.
