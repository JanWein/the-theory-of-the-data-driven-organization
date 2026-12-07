# Applications in Banking and Financial Operations {#ch-banking}

A treasury desk decides whether to reserve emergency funding before a settlement window. A previous report says there is enough cash. The current effective balance, eligible holds and confirmed payments alter that inference. Use ordinary funding as $a=0$ and an incremental line reservation as $a=1$.

## Reconcile the information before computing the payoff

In millions, opening balance is 2.00, accepted credits .45 and accepted debits .38. True booked close is 2.07. An extract omits a valid .04 debit and shows 2.11. An active unposted .12 hold makes actual available balance 1.95 under this example's rule. The observed extract therefore overstates available resources by .16 million when used for today's liquidity. Signed reporting and an actual booking decision need cutoffs, classification and authorization appropriate to each. Reconcile booked, pending, reversed and cancelled status against independent confirmations. [@bcbs239; @bcbs239followup2026]

Let $\theta=1$ indicate that a line reservation prevents a timing loss, and let $V=40,000$ and $c=8,000$. Absent further evidence suppose $p=.30$. Then ordering the reservation yields $pV-c=4,000$ and is preferred if lawful and available. A current authorized ledger and clearing observation gives two equal-sized classes, with posteriors $.10$ and $.50$. The comparison is
$$
G_{\rm good}=\tfrac12[.10V-c]^++\tfrac12[.50V-c]^+=6{,}000,\qquad
G_0=[.30V-c]^+=4{,}000 .
$$
Reserve only in the second observed class. Usable evidence can support up to $2,000$ per eligible window at full quality, before new fixed expenses and time loss. The gain depends on which funding action changes following the report.

## Timing, close and model risk

An accurate feed can still arrive after the reserve window. Test days with high loss dependence, current permissions and reconciliation at the cutoff. Supervisory and internal obligations for risk data, governance and model validation depend on actual role, jurisdiction and contractual obligations. A live risk signal and a signed report can use a common product with distinct acceptance. The cited banking guidance gives a framework for proportionate model risk work in scope. Generative or agentic systems and external tool rights require applicable governance for their actual use. [@bcbs239; @fedsr262026; @fedsr26scope2026]

## Exercises

**45.1.** Using the worked reserve comparison, determine $W$ per window relative to ordinary funding already optimized on $p=.30$ if current evidence is usable with probability $.75$ and its per-window resources cost $1,100$.

**45.2.** Keeping the two-posteriors situation, raise reservation cost to $12,000$. Compare best uninformed and informed decision values at $q=1$. Explain what changes in the uninformed choice.

**45.3.** A daily regulator-facing report and an intraday funding application both use the same reported balance. Define evidence and a cutoff test that would justify different treatments of a pending payment.
