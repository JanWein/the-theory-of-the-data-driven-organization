# Analytical Modeling, Snapshots, and Histories {#ch-analytical-models}

The true resource value of a decision can remain stable while the reported estimate of $V$ changes. Fact grain and observation time determine which aggregate can estimate the intended input to the payoff.

## Joins change arithmetic when the grain is wrong

Let $P_{ih}$ be payments for claim $i$ and item $h$. The intended paid amount at a cutoff is $P_i=\sum_h P_{ih}$ over distinct eligible transactions. Suppose the case has $m_i$ separate attachments and the analyst joins all attachment and payment rows on claim ID. The join repeats each payment once per eligible attachment. For cases with $m_i\ge1$,
$$
\widehat P_{\rm join}-P_{\rm true}
=\sum_i m_i P_i-\sum_i P_i=\sum_i(m_i-1)P_i .
$$
With zero attachments, an inner join instead omits the entire claim and a left join has a different count. Pre-aggregate at declared grain, then join authoritative projections. [@kimballross2013; @linstedt2015]

For one claim use two payments of $80$ and $120$ and three attachments. The join creates six rows and sums to $600$. The true amount of paid resources is $200$. Suppose a validated intervention model in a special use gives conditional avoidable cost equal to $.05 P_i$ and an intervention consumes $12$. With correct evidence this increment is $10-12=-2$ and ordinary handling is preferred. The wrong input implies $30-12=18$ and the fitted rule intervenes. The bad join creates a $2$ actual expected loss in that case, even though its own model ledger reports $18$ gain. Do not infer the percentage relation from payment data alone.

## A snapshot is an observation at an identified time

Transaction facts and balances have different additive properties. Daily end balances $200$ and $240$ can give $440$ dollar-days under one-day step conventions. They cannot establish $440$ in paid transactions. The difference $40$ is a net balance change, possibly reflecting revisions, cash and other movements. A claim-level status on a given date is a different object from a run of observations as lookbacks. Conformed dimensions and explicit periods allow comparisons across domains while preserving differences in grain. [@kimballross2013; @iceberg]

In a late correction, changed valid-time status does not establish that the handler knew the information. An authorized product can retain business observation rows and mappings even after expiry of technical table snapshots. To test economic performance, reproduce eligibility, input attributes and recorded version at the action's notice date, then handle corrected outcomes on a separate defined evaluation boundary. Document which facts can be safely restored if old physical snapshots are gone. [@odf2026; @w3cprov]

## Exercises

**23.1.** Claim A has $P_A=300$ and four attachments. B has $P_B=200$ and one. Find correct and naïve summed payment and the resulting actions under $.05 P_i-12$ for each claim. Report actual gain of the naïve policy.

**23.2.** A historical close contains balances of $30,000$ and $15,000$ at date 0 and $34,000$ and $12,000$ at date 1 for two domains. Reconcile change and give a separate quantity if adding across dates is useful.

**23.3.** A correction published in June changes a May event and no physical May file snapshot remains. Specify evidence capable of reproducing the view available at the May decision, and the fields to keep for a restatement.
