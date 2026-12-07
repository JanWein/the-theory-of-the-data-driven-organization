# Assurance for Automated Decisions {#ch-ai-assurance}

A candidate action passes a score threshold and proceeds if a person approves it. Human oversight can remove mistakes and introduce false stops, delay and expense. Its value depends on how the person can see the evidence, what action rights they have and which cases receive limited review time.

## Review only where it can change a decision

Among proposed calls group $j$ has true state probability $p_j$. Before review the expected per-proposal value is $Vp_j-c$. Assume the reviewer stops a fraction $h_0$ of calls on type zero and $h_1$ of calls on type one, and review costs $k_R$. Conditional on the proposal and named group, value of review relative to making the call immediately is
$$
(1-p_j)c h_0-p_j(V-c)h_1-k_R .
$$
The first term avoids unnecessary effort. The second loses valuable calls. A reversible task and an adverse high-impact action can have different allowed alternatives and consequences. The model treats review of a proposal with no recommendation change as pure cost, unless it supplies separately required assurance or later value.

With $h_0=.50,h_1=.05,k_R=2$ and the usual $V,c$, review adds $1.63$ per case at $p_j=.30$. At $p_j=.60$, it reduces modeled value by $.74$. Higher $p_j$ up to these values leaves fewer false calls to prevent and more useful ones to stop. If paid reviewers can improve $h_0$ or reduce $h_1$ with costly learning, test actual safeguards and model incentives. For a common review budget apply the per-slot comparison under admissible duties, like [Chapter 3](#ch-uncertainty). Some consequences require review independently of this dollar comparison. [@nistai2023; @amershi2019]

## Test independence of judgment and the actual remedy

Evaluate assisted and ordinary human conditions with comparable workload and an appropriate design. Observe wrong deference, useful overrides, time, final action and access to correction. A reviewer's agreement with an automated proposal can reflect common mistaken evidence. A reason recorded before displaying the suggestion can help test one form of overreliance. A nominal approved-by field is inconclusive unless staff have resources, evidence and power to intervene. Empirical evidence on human–AI work shows why the comparator and specific task matter. [@bansal2021; @bucinca2021; @vaccaro2024]

Register intended purpose, actors, current legal and policy scopes, artifacts, tests and scope for independent challenge. A service assistant and a decision that affects access or pricing can have different validation and applicable obligations. Review the current rules for the actual role and use. Preserve a lawful channel for affected people to challenge data and merits, to stop a defective route, correct decisions and reevaluate results after a material change to model, evidence or authority. [@euai2024; @euaiomnibus2026; @eiopa2025]

## Exercises

**42.1.** For the worked review rule find the maximum $p_j$ at which discretionary review pays before shared fixed cost. Verify the inequality.

**42.2.** In 1,000 proposed operations, 300 have $p_j=.30$ and 700 have $.60$. If 200 slots are available, allocate replacements and compute additional value. Compare with using all slots uniformly by random proposal.

**42.3.** A supplier updates the model while keeping its name. State a valid partial service, a scope for independent revalidation and evidence that a person can effectively correct a previous affected case.
