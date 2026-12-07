# Data Products, Contracts, and Service Objectives {#ch-data-products}

A data product commits to a service with known eligible requests, a scope, and a declared quality or reliability target. A product meant to support early calls can promise that usable evidence will be delivered before the call cutoff. Let $q$ be its delivered usable rate, with the qualifications of [Chapter 1](#ch-information-value), and let $G_{\rm good}=5.12$ for timely evidence.

## Reliability has a price and a boundary

Two possible service levels offer $q_L=.70$ and $q_H=.90$. Holding usable signal quality and the fallback fixed, the case value of higher service has the annual effect
$$
W_H-W_L=N(q_H-q_L)(G_{\rm good}-G_0)-(K_H-K_L).
$$
In 10,000 eligible cases, the increment in $NG$ is $10,000(.20)(5.12)=10,240$. If the higher tier requires $11,000$ more annual engineering and review effort, the net change is $-760$. If an operative service promise requires $q\ge.85$ and specifies the observed population, only the higher tier is eligible among these two. A $G$ estimated from a much broader service can misprice the gain in this specific class.

With a target $q^\star$, an error budget over $N$ eligible uses is $N(1-q^\star)$, assuming the relevant unit of failure is an eligible use. The target needs a clock, event and measurement boundary. In a period of 10,000 eligible cases at $.90$, acceptable ordinary misses number 1,000. A service can meet the count while systematically missing a protected class or exposing data. A legal or policy boundary constrains actions independently of budget. For a service made of sequential stages, $q=\Pr(Q_1)\Pr(Q_2\mid Q_1)\cdots$. Standalone supplier uptime is insufficient for the product chain. [@jonescontracts2023; @sre2016]

## Commit to the right thing

A supplier may control version stability, production of meaning and response to incidents. A consumer chooses its own allowed fallback and validates compatibility. Data contracts can commit to schema, identity, freshness, revisions and a contact. Publish the difference between latest accepted, failed, withdrawn and still pending. Test whether a new version can be used on cases with rights changes and late responses. Charging a service credit reallocates money and may provide useful discipline if its verification is independent. A hard limitation on support capacity requires the task and budget for higher reliability. The incentive analysis in [Chapter 12](#ch-people) separates funding from the real effort spent.

Suppose two consumers rely on a mapping with different deadlines. The first can tolerate four hours and gains $NG$ from a scheduled batch. The second loses most of $V$ after 15 minutes. A product can provide a safe fast path and a certified historical path with distinct guarantees. Treat the second interface as an economic change at its actual deadline and include its cost. Publishing a weaker average service claim can enlarge the catalogue while preserving the original shortage.

## Exercises

**18.1.** Contract L has annual cost $18,000$ at $.70$, and H $29,000$ at $.90$. Compute $W$ for each with common benchmark, and the extra volume at which their scores tie if all costs stay fixed.

**18.2.** Two serial steps deliver $98\%$ probability of completing the first and $95\%$ conditional completion of the second. Compute end-to-end usable coverage and number of misses at 20,000 eligible uses. Which target can an upstream supplier claim from this alone?

**18.3.** Define a contract test for a metric that must be certified by 10:00 and for a late correction at 10:10. What can be charged, trusted and revised?
