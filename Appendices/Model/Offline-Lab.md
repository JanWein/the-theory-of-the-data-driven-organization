# Offline Evidence and Execution Lab {#app-model-lab}

The workshops develop a sequence of evidence, controlled comparison, trace review and exact draft approval. In the two local exercises below the source claims, permission and effects are fictional. Python's standard library suffices. The reader can also reason through each fixture by hand. [@workshop2026; @sovereignos2026; @odf2026]

## Evidence and the action set

Ufer's independent fictional example compares an authorized order for twelve units, a verified receipt for eight, and an unverified extracted estimate. The workflow can route to internal reconciliation, wait for a prior request, propose review or halt for insufficient scope. A signed permission to include a draft in a recommendation applies to the exact artifact and purpose. Treat ordinary handling as reference and specify what work the proposal can actually change. Approval supplies no data about effects from operations outside that purpose.

| Fixture | Permitted disposition under the standard rule |
|---|---|
| Partial acceptance | Reconcile verified order and receipt internally. |
| Already requested | Wait for the documented outstanding request. |
| Insufficient evidence | Stage a specific internal proposal for review. |
| Restricted source | Halt without exposing case facts. |

~~~text
python Lab/governed_review.py --case all --compare
python Lab/governed_review.py --case missing-evidence --review approve
python Lab/governed_review.py --case missing-evidence --review reject
~~~

Compare the original and changed behavior on the same fixtures. Identify which cases alter a potential decision, whether the change is permitted, and how extra review contributes to $K$. Observe the already-requested case. The alternative creates a redundant draft. Verify that approval and rejection refer to the same draft digest and that the restricted output exposes only a narrow route and trace. The exercise tests fixed paths and review rules. The value in a real activity would require its actual population, costs and measured effects.

## The number of accepted effects

A temporary local queue records a durable receipt in the following exercise. A checkpoint records the intent separately. Set $M$ equal to the observed number of destination effects for the case. Force an ambiguous acknowledgment and compare the resumed workflow's evidence with the independently observable outcome.

~~~text
python Lab/durable_review.py --case all
~~~

| Fixture | Resumed disposition | Effects |
|---|---|---:|
| Confirmed | Read saved result. | 1 |
| Lost acknowledgment | Recover original receipt. | 1 |
| Changed draft | Require new review. | 0 |
| Unresolved state | Pause for resolution. | 1 |
| No prior effect | Submit the same allowed intent. | 1 |

When the destination is unresolved, the worker cannot see $M=1$ even though the fixture evaluator can. Repeating with a fresh identity could cause a second effect. Use the loss formula in [Chapter 41](#ch-agent-execution) to explain its anticipated cost and why the first effect's benefit occurs once. Attempt the same key with changed content in a controlled local test or reason about the rejection. Then introduce a time at which approval expires and specify what remains available to a reviewer. No genuine payment or external send is part of these labs.
