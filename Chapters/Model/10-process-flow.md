# Processes, Queues, and the Design of Work {#ch-process-flow}

In [Chapter 4](#ch-sequential-learning), late evidence changed the value of contact. The same issue arises when a dataset is correct but its serving process waits. Let $H$ be the time from arrival to the last useful instant for an extra call. If all in-time cases receive equally effective evidence and late cases revert to ordinary service, $q=\Pr(T\le H)$ for end-to-end delay $T$. When the queue is independent of case type and signal result, this $q$ is the scalar in the benchmark.

## Delays alter the experiment

Consider a stationary first-come, first-served queue with Poisson arrival rate $r$, independent exponential service rate $\mu>r$ and one server. In the M/M/1 model total time in system is exponential with rate $\mu-r$. Thus
$$
q(H)=1-e^{-(\mu-r)H},\qquad \mathbb E[T]=1/(\mu-r).
$$
A derivation uses the geometric distribution of jobs seen by a Poisson arrival: conditional on seeing $n$ jobs, memorylessness gives a sum of $n+1$ exponential service times. Averaging the Laplace transforms of those sums over the geometric probabilities gives $(\mu-r)/(\mu-r+x)$ at argument $x$, the transform of the stated exponential. Under general stable conditions Little's law still gives average in-process inventory divided by matching exit rate as average flow time. It does not give the deadline probability without additional information about the delay distribution. [@little1961; @queuecourse]

## Value of faster handling

Let $r=8$ and $\mu=10$ per hour, $H=.5$ hours. Then $q=1-e^{-1}\simeq .6321$. Raising service to 12 under fixed arrivals gives $q'=1-e^{-2}\simeq.8647$. Keeping $G_{\rm good}=5.12$ and $G_0=0$, the extra value per eligible case is $(q'-q)5.12\simeq1.19$. For 10,000 notices it is about $11,906$. If the increment in $K$ for staffing is $10,000$, the modeled improvement is about $1,906$. A reduced average wait of one quarter-hour has a distinct value if people also gain from speed on cases whose decision did not change. Include that benefit only when separately estimated and outside the payoff already used.

Actual arrivals can surge together with service difficulty. Giving urgent cases priority may make $q$ depend on $\theta$ or $s$. Relief at intake can push more work to a second queue and reduce end-to-end coverage. Test product completion rather than one system's response. Reconcile starts, completed cases, timeouts, missing requests and abandonments in each boundary. An event log can help trace which tasks repeat or arrive late if its case association and observation window are known. Compare routine and peak periods before interpreting the gain. [@aalst2016; @trist1951]

## Exercises

**10.1.** With $r=8,\mu=10$, find $q$ for $H=.25$ hours. Compare $W$ with the half-hour benchmark at $N=10{,}000,k=.80,F=12{,}000$. Hold effectiveness of accepted calls fixed.

**10.2.** At $N=10{,}000$ and $H=.5$, how much can Ufer spend to increase $\mu$ from 12 to 14 in this model? Explain why the increment is smaller than from 10 to 12.

**10.3.** A queue dashboard divides all observed cases in progress by recorded completions. Some cases abandon without a completion event and the abandoned cases are predominantly urgent. Explain which parts of the theoretical comparison need repair.
