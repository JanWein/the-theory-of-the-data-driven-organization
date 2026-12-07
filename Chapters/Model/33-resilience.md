# Provenance, Auditability, and Resilience {#ch-resilience}

During an outage Ufer falls back to ordinary handling. Recovering two hours sooner saves decision opportunities only if the restored evidence and rights meet the original scope. Define recovery time as the interval until a scoped service resumes, and recovery point as the recoverable information cutoff. Both affect what can actually be used.

## The payoff to reinstating service

Suppose outages occur an expected $m$ times a year, each over a period with eligible flow $r$ per hour. This model assumes separate outages and unaffected fallback. A safe restoration reduces duration from $T_L$ to $T_H$. Timely cases would otherwise provide the same usable decision gain $G_{\rm good}-G_0$. With all eligible cases in the recovered window now served, annual added gross value is
$$
m\,r(T_L-T_H)(G_{\rm good}-G_0).
$$
A real design may protect only a right class or certain workload. Multiply by a documented conditional recovery probability or integrate the time-specific gain during the recovered window. An outage at a deadline can have a separate joint cost, as in [Chapter 14](#ch-portfolio). [@nistcontingency2010; @nistincident2025]

With four disruptions a year and steady flow of 80 per hour, reducing disruption from three hours to one recovers 640 opportunities. At benchmark gain $5.12$ this is $3,276.80$. If independent rehearsal, support and capacity cost $2,600$ more, annual net improvement is $676.80$. A 90-minute mandatory recovery objective limits feasible alternatives separately. An application can display a screen within the hour while only showing evidence before a required point. That by itself does not resume a usable service.

## Reconstruct instead of rewriting history

A missed or disputed approval needs its own observation time, product release and effect record. At 13:15 the service fails. Restoring to a 12:50 snapshot leaves a 25-minute point gap. Reconciliation of an independently authorized journal through 13:10 reduces it to five minutes. A 20-minute point target is met only after validating that journal and associated grant and interpretation states. Showing the restored dashboard at 14:05 falls within a 90-minute time objective if the usable service is available at that point. The destination's receipt can establish an accepted effect despite an earlier timeout. A recalculation from fresh evidence supports a different conclusion from reconstructing what an actual person could know and do. [@w3cprov; @odf2026; @nistcontingency2010]

A reliable route keeps enough authorized version and lineage detail for review, withdrawal and notification, with end-to-end reconciliation before resuming sensitive uses. Rehearse common failures in the source, catalogue, security or model provider rather than only uncorrelated local failures. Price duplicated and missed effects as well as availability.

## Exercises

**33.1.** If the restoration above covers only 75% of recovered opportunities independently of type, compute incremental value and whether annual cost of $2,600$ is covered.

**33.2.** A failure happens at 15:10. A service displays output at 16:00 from a 14:40 backup, then verified journal reconciliation and permission checks complete at 16:04 through 15:05. Evaluate a 60-minute time limit and 10-minute point limit.

**33.3.** A March update changes the effective January classification of a February case. State the two distinct analytical questions and which evidence supports each.
