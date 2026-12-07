# Performance and Economics of Data Platforms {#ch-platform-economics}

Two supported platform plans can price a request differently and meet different tails of the service distribution. Count requests eligible for the decision, including timeouts and safe refusals, and distinguish permitted abstention from failed service where the promise requires an answer.

## A financial and service crossover

Let plan $j$ cost $F_j+Nk_j$ and produce $q_j$ usable results with the same conditional gain $G_{\rm good}$. Under ordinary fallback and the benchmark independence conditions,
$$
W_B-W_A=N[(q_B-q_A)(G_{\rm good}-G_0)+k_A-k_B]-(F_B-F_A).
$$
If the bracket is positive, it gives the increase in net advantage for each eligible request up to the point where performance or unit cost changes. It reflects success and spend at the same functional unit. A cost per completed call answers a different question.

Use $F_A=12,000,F_B=24,000,k_A=.45,k_B=.30,q_A=.72,q_B=.90,G_{\rm good}=5.12,G_0=0$. The per-eligible improvement is $.18(5.12)+.15=1.0716$. The crossover is about $11,198$ eligible requests. At $N=10,000$ the alternative with higher fixed investment loses by $1,284$. Faster service beyond the user's last decision time has zero deadline value under this simplified objective. Its ordinary latency, cost and competing workloads can still matter. [@finopsunit; @focus2026]

Suppose 1,000 finished jobs include 990 that finish by the deadline, and 250 eligible jobs never return. Observed timely completion is $990/1,250=.792$. The completed-job fraction $.99$ cannot be used as $q$ in the economic comparison. Similarly a cost estimate per finished execution needs to account for failed work, storage, recomputation and retained evidence. Under binding service assurances, a plan can be precluded by peak behavior despite strong average cost.

## Allocate the footprint at a declared scope

Account for fixed shared capacity and measure whether an extra workload requires new compute, storage or operator support. Internal allocation can change local incentives and least-cost use. An attributed charge alone does not remove a consolidated cost. Resource use such as energy can be a separate constraint or an external cost when a defensible valuation and boundary exist. If emissions per accepted response fall from two units to 1.6 while accepted volume climbs by 50%, absolute measured emissions within the same boundary rise by 20%. Review time, shared asset and workload displacement before making a broader claim. [@sci2024]

## Exercises

**27.1.** At $N=15,000$ compute added annual advantage of B. Give the minimum $G_{\rm good}-G_0$ for B to win at that volume.

**27.2.** A release has 9,500 timely eligible outcomes and 500 additional completed late jobs, plus 2,000 missing jobs. Find the fraction that would be reported from completed jobs and the actual timely eligible fraction.

**27.3.** A common service allocates $30,000$ to one domain using request count. That domain can cut measured requests by moving a batch elsewhere and retaining protected copies. Describe incremental cost and evidence before deciding.
