# Unstructured Data, Multimodal Evidence, and Knowledge {#ch-knowledge-multimodal}

An invoice estimate lists twelve authorized units. A receipt substantiates eight units delivered. The two quantities concern different facts. An AI system may require both documents, a time match and a permitted audience to support an internal follow-up. Retrieval coverage becomes a probability of joint events.

## From item recall to usable evidence

Let $A$ be retrieval of a correct and authorized order and $B$ retrieval of the corresponding receipt, both by the deadline. The relevant evidence coverage is
$$
q=\Pr(A\cap B)=\Pr(A)\Pr(B\mid A).
$$
Suppose eligible retrieval rates for each alone are $.90$ and $.80$. Without any restriction on their dependence, $q$ lies between $\max(0,.90+.80-1)=.70$ and $.80$. Independence would give $.72$. If joint success produces the reference action information at the same gains under the independence-from-type premise, per-eligible improvement relative to ordinary handling lies between $.70(5.12)=3.584$ and $.80(5.12)=4.096$. The same item success rates leave an annual $5,120$ range at 10,000 uses. Measure joint correctness by case. An unauthorized match is outside scope even if both files are technically available. [@lewis2020; @huyen2025]

Suppose better receipt recognition raises its marginal rate from $.80$ to $.85$. Under independence of the two retrievals, remaining eligible and authorized conditions fixed, the joint increment is $.90(.05)=.045$, worth $2,304$ annually. If the added receipts belong mostly to cases with missing orders, the gain can be close to zero. A test set should hold the intended pair and describe orders that are missing, ambiguous or denied. Measure the overlap of improvements directly.

![Dated evidence follows its source and scope across parsing, retrieval, generation and review.](Figures/16-evidence-retrieval.png){width=93% #fig-retrieval-chain}

## Preserve the extraction claim

Document parsing needs version, page or region, row and header, units, business and observation dates and authorized linkage. An extracted number can be a candidate and a verified line can be reasoned from under a specific workflow. Distinguish an ordered maximum from a recorded receipt quantity when comparing events. Store indexes and their expiration rules under the allowed purpose. Search can combine exact terms or reference codes with dense retrieval for paraphrases, then rerank under the available evidence and rights. A long context still has ordering and coverage limitations. Use trustworthy structured queries for exact arithmetic on supported inputs. A knowledge graph can encode scoped relations and retain which are inferred or verified. [@robertson2009; @reimers2019; @liu2024; @w3cprov; @workshop2026]

An authority document in retrieval can give relevant guidance within its scope. The execution policy must independently decide current permissions for recipients and operations. Reviewed documents are evidence under separate controls. Bind the resulting assertions to sources a person can inspect.

## Exercises

**38.1.** In 100 eligible cases, current retrieval finds the order in 82 and the receipt in 75. Both are present in 63 cases. Compare observed complete coverage with the independence forecast and algebraic bounds.

**38.2.** A better parse preserves the correct headers in 14 extra cases. In nine of them the second required document is already available and valid. For every extra complete case assume a measured resource gain of $8$. The improvement would run at 100 repetitions of the same volume per year and cost $6,000$. Compute expected annual value after cost.

**38.3.** An index contains a current policy, an expired predecessor and a supplier's annotated copy. Design an evidence contract and trial case for a reliable current answer.
