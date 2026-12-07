# Self-Service Platforms and Technical Layers {#ch-platforms}

Each of several domains can build a path from source to a usable observation. A common platform supplies repeatable publication, authorization, cataloguing and restoration. Its fixed work can serve more than one domain, and its capacity and failure dependencies are shared. Let $j$ index domain decision populations.

## Platform costs and admissible use

Local operation costs $F_j$ in domain $j$ and supports usable coverage $q_{Lj}$. A common path costs fixed $F_P$ plus domain-specific adaptation and support $f_j$ and provides $q_{Pj}$. With a matched usable gain $G_{{\rm good},j}-G_{0j}$ and common variable costs, the resource difference is
$$
W_P-W_L = \sum_j
\left[N_j(q_{Pj}-q_{Lj})(G_{{\rm good},j}-G_{0j})+F_j-f_j\right]-F_P .
$$
Each term follows the decision account. It is an incremental gain only where both sides can operate at the stated rights and service. If the common path changes semantics or action costs, compare its actual $G$ directly. [@reishousley2022; @uttamchandani2020; @serra2024]

For $n$ identical domains let $N_j=5,000$, $q_L=.75,q_P=.80$, $G_{\rm good}=5.12$, $G_{0j}=0$, $F_j=14,000$, $f_j=5,000$, and $F_P=50,000$. Each participating domain accounts for $1,280$ more gross action value and $9,000$ of savings in duplicated work before fixed platform cost. The common path leads when $n(10,280)>50,000$, first at five domains. At three it loses $19,160$ before other service effects. Financing and mandatory interoperability can justify other choices, which require their own comparison.

![Realizable coverage depends on the full path of production, authorized serving, and use by decision makers.](Figures/07-technical-layers.png){width=93% #fig-layer-path}

## Match workloads to actual guarantees

A warehouse query can serve analysis with scan-oriented computation. An operational transaction needs evidence of the current committed state and any constraint on the next action. A lakehouse or table format may support versioned analytical observations. A virtual layer can expose a shared interface to heterogeneous data. The user of each path still needs tested identity, business meaning, release and recovery. A platform design allocates compute, serving, and governance across these boundaries. [@armbrust2021; @iceberg; @datalayer2026]

If a shared peak engine has 160 usable units per second, a lookup may require 110 units, recovery 15 and a certified report 12. An export that needs 30 cannot run at full size with the others, since only 23 remain. Delaying the export can preserve the action profile. A staffing or deadline change alters the economic loss. Do not count both nominal service promises as $q_P$ unless they can hold under the same demand. Rehearse a permitted and revoked use, service under contention, and recovery after lost platform state.

## Exercises

**21.1.** If the common path has lower coverage than local operation by $.03$ per domain, compute the smallest $n$ where it leads under the same fixed and per-domain costs.

**21.2.** Five otherwise identical domains adopt the original common path. An expected shared outage imposes $4,000$ of additional real cost, occurring in the same annual account. Which route now has greater expected value?

**21.3.** A service provides historical dashboards and immediate decisions on actual bookings. Specify which layer must substantiate timeliness and authority for each, and a check for shared contention.
