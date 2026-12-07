# Databases, Transactions, and Consistency {#ch-database-systems}

Two handlers see one remaining review slot and each has a legitimate high-value case. At the moment of reading, both individual choices look eligible. The joint feasible set contains at most one accepted reservation. The constraint belongs where the effect commits.

## Concurrency and the value of coordination

Let $a_i$ stand for an actual accepted assignment. If only one slot exists, $\sum_i a_i\le1$. A store that permits two reservations after concurrent reads of a stale counter changes the physical outcomes, even if a policy $\pi$ was specified within the feasible set. Under snapshot isolation, writes to distinct reservation rows can both commit unless a shared invariant is enforced. A serializable transaction or an atomic update of a protected budget row can make the choices equivalent to a legal order for this invariant. Timing and independent failure assumptions determine whether a remote service can verify that outcome. [@bailis2015; @kleppmannriccomini2026]

To compare architectures on a boundary where excess action is allowed and compensated, suppose $M$ decision windows have overlap probability $h$. One candidate is extra during an overlap. It would have expected benefit $\bar v_{\rm extra}$ from the action alone and cause real additional loss $L_c$ in displaced work or recovery. A stronger control removes that action, recovers no other benefits, and has extra cost $K_c$. Its net advantage is
$$
Mh(L_c-\bar v_{\rm extra})-K_c .
$$
If the second candidate could never be served, charge only actual effects, such as a failed appointment and rescheduling. If overcommitment is prohibited, use the payoff only to compare admissible methods of enforcing the constraint.

For $M=1,000,h=.10$, let the average increment from the extra action in an overlap be $64/3$ dollars, the benchmark positive-class average. Overbooking causes extra loss $L_c=60$. The gross avoided loss is $100(60-64/3)\simeq3,867$. At $K_c=2,600$ the control is preferable by about $1,267$. If waiting for coordination loses $900$ of separately verified action benefit, it reduces that advantage to about $367$. The practical choice involves reader staleness and write atomicity as different concerns.

## Evidence at the commit boundary

For a known outage, a read may lawfully show a prior snapshot with its age while an authoritative reservation waits. A formal partition trade-off depends on the specified availability and consistency model. A local commit log can preserve accepted order under stated replication assumptions. A second service needs its own outcome evidence. Retry with a stable action identity, verify the recorded outcome after timeout, and permit a replacement only under current authority and safe effect rules. [@gilbertlynch2002; @raft2014; @odf2026]

Choose storage layout for intended transactions and queries. A row-based lookup can use a selective index and enforce a write constraint. Column scans often help aggregation of a few fields. The plan that reads fewer bytes preserves value only if it returns equivalent state and scope under a comparable deadline. Include index maintenance, reconciliation work and operational risk in the assessment. [@codd1970; @kleppmannriccomini2026]

## Exercises

**22.1.** With $M=1,000$, $\bar v_{\rm extra}=64/3$, $L_c=60$, and $K_c=2,600$, find the break-even overlap frequency. Ignore incremental delay.

**22.2.** Only one of two concurrent positive cases can be served. Their posteriors are $.75,.55$. Calculate the best allocation and loss if the weaker case obtains the only slot first. State when the higher priority can be guaranteed.

**22.3.** A booking times out after submission during an outage. Design the smallest test that establishes whether it has accepted twice and what the user knew at the time.
