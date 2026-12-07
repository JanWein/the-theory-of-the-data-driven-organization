# Durable Agent Execution and Operational Control {#ch-agent-execution}

An agent proposes an internal review item. A human gives limited approval and the system requests a destination action. If the destination accepts but its response is lost, the workflow may believe the action is pending. The recommended choice and the actual effect belong to different variables. In the baseline $a=1$ counts one completed authorized effect. An extra duplicate may add cost and no repeatable benefit.

## From intent to outcome

Let $M$ be the number of copies of an intended effect that are actually accepted for a proposed action. Assume effects are in scope, the benefit accrues at most once, ordinary handling is the fallback, and each accepted effect incurs $c$. Let $L_R$ denote additional harm per duplicate, such as cross-team correction. The effect payoff is
$$
V\theta\,\mathbf 1\{M\ge1\}-cM-L_R(M-1)^+ .
$$
At $M\in\{0,1\}$ this reduces to the common model with $a=M$. An uncertain acknowledgment changes what the worker knows about $M$. A fresh key requests a new intent and can increase $M$. A durable reconciliation checks the exact authorized object, records the destination receipt, and repeats only a safe and still authorized request under the same identity when reliable rules permit. If the effect remains unresolved, defer to the appropriate authority. [@odf2026; @langgraphdurable; @workshop2026]

## Price a reliable recovery path

Take 10,000 eligible cases and 2,400 accepted positive-case intents under the benchmark. In 5% of the submitted intents the acknowledgment is ambiguous. In a hypothetical comparison, suppose a weak path creates another effect in $.60$ of these cases and a governed journal path in $.01$, with equivalent first completions and no more than one extra effect. If a duplicate uses $c=12$ and another $L_R=30$ of real resources, the expected saving is
$$
2,400(.05)(.60-.01)(42)=2,973.60 .
$$
Extra journal and recovery cost of $2,200$ and independently estimated delay loss of $500$ give net improvement $273.60$. A policy barring duplicate sensitive effects is a separate constraint. The example explains the economic benefit of removing a failure pathway even where the comparison route would be rejected on other grounds.

![The prepared intent, approval and accepted outcome are distinct, with reconciliation after ambiguous acknowledgment.](Figures/17-agent-execution.png){width=93% #fig-intent-sequence}

## Scope of replay

A checkpoint needs task and node state, evidence versions, current grant requirement, immutable intent and action identity. A receipt is evidence given by the destination. Retrying computation after a lost response and executing a new business event are separable. Access at resumption can expire. Validate approver, exact artifact, audience, parameters and time of current use. Budgets for calls, resources and delay can set a lawful stop. Trace identifiers and durable outcomes without retaining unnecessarily sensitive payloads. [@sovereignos2026; @opentelemetry]

The offline exercise in [Appendix C](#app-model-lab) uses a local review queue, a worker checkpoint and fixed synthetic inputs. It demonstrates the difference between confirmed state and an unresolvable request. It can supply operating evidence for the fixture and no forecast of how an external model would reason on live cases.

## Exercises

**41.1.** With the original costs and rates, find the minimum ambiguous-acknowledgment probability that justifies the governed route on expected resource value.

**41.2.** A supervisor approves inclusion of a reviewed draft in a recommendation. During a restart a new draft and a different audience appear. Give the relevant state transitions and classify a timeout on the old approved intent.

**41.3.** Suppose a stricter controller prevents the last $.01$ of duplicate probability conditional on ambiguity. It loses 20 unique effects, each with expected net gain $20$. Is it better at the supplied payoff? State an independent condition for adopting it.
