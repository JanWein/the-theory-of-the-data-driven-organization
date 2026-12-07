# Sovereignty, Supplier Risk, and Exit {#ch-sovereignty}

An organization depends on a hosted evidence route. A right to export files can support continuity if it comes with meaningful histories, authorized identities and enough operations to make another route usable. Sovereignty thus changes the feasible continuation policy after a supplier withdrawal or other disruption.

## Value of a credible exit option

Let $I_X$ be the cost now to make a tested option available. Assume a disruption one year from now has probability $p_X$. Lost value under the incumbent and standby are $L_L,L_H$, including documented costs, upstream dependencies and harm in scope. Under risk neutrality and a common normal outcome, the incremental present value of readiness is
$$
-I_X+\frac{p_X(L_L-L_H)}{1+r_d}.
$$
If readiness succeeds with probability $\rho_X$ conditional on the disruption and the remaining outcome equals the incumbent, multiply avoided loss by $\rho_X$. Exit is an operational state with assumptions, not an unconditional property of portable files. It can also be required by policy. [@eudataact; @dora2022; @sovereignos2026]

Take $I_X=30,000$, $L_L=650,000$, $L_H=120,000$, and $r_d=.05$. Tested independent readiness needs $p_X\ge30,000(1.05)/530,000\simeq.05943$. At $p_X=.08$ its expected value is about $10,381$. If one common key or identity authority works in only 75% of withdrawal events under study, the adjusted expected avoided loss is $.08(.75)(530,000)$ before discount. Value falls to about $286$. The scope of acceptable fallback and related risk needs independent evidence.

## What has to move

Test custody, current grants, semantic and product definitions, signed evidence, pending effects, recovery, supplier contact and people qualified to take ownership. Data residency and secure encrypted backups can be useful components. Effective reversibility also needs recoverable keys and the authority to use data in the new place. A provider-neutral interface can support migration, while tested behavior of downstream tools and models can change. If it carries a pending operation, reconcile it before any otherwise lawful replay. [@eudataact; @edpbtransfer2021; @odf2026]

In a regulated setting refer to the current requirements for the actual entity, service and function. Contractual switching rules and business continuity tests answer separate questions. An independent exit drill gives ordinary and unfavorable cases with compatible outputs under a real deadline. Evaluate what historical authority can be demonstrated and whether the alternative can both allow and revoke actual access. [@dora2022; @nistcontingency2010]

## Exercises

**34.1.** Under the original fully effective standby, annual maintenance of $8,000$ is paid at the end of the year. Compute break-even $p_X$ and expected value at $.08$.

**34.2.** Keep zero maintenance and $.08$ disruption probability. Find the minimum conditional exit success $\rho_X$ for a nonnegative expected investment value.

**34.3.** A migration preserves open-format data but permission logs are readable only by the incumbent and model outputs change under the new provider. Specify two separate tests that justify an estimate of exit value.
