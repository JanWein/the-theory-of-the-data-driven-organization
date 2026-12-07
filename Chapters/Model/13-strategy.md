# Data Strategy and Organizational Capabilities {#ch-strategy}

The six capabilities in *How to Become a Data-Driven Organization* can affect the same outcome. People determine the response to evidence. Quality affects its error rates. Architecture affects timely availability and cost. Governance defines allowed use and supports credible verification. Automation converts a decision into an actual result. AI can supply an experiment, lower search or review cost, or change the reliability of a recommendation. Treat these as changes to the common terms, and test which change is binding for a concrete decision. [@hebborn2026guide; @awati2023; @cdo2021]

## When two investments raise each other's return

Let $x,y\in\{0,1\}$ be an architecture improvement and an evidence improvement. Suppose $q_x$ increases with architecture, and gross value of the usable experiment $G_{\rm good}(y)$ increases with evidence quality. Keep eligibility, ordinary fallback $G_0=0$, action cost and capacity fixed. Let $K_{xy}$ record total annual incremental service costs on a common boundary. The surplus is $W_{xy}=Nq_x G_{\rm good}(y)-K_{xy}$. The difference in the return to doing $y$ with and without $x$ is
$$
\begin{aligned}
W_{11}-W_{10}-W_{01}+W_{00}
&=N(q_1-q_0)[G_{\rm good}(1)-G_{\rm good}(0)]\\
&\quad -(K_{11}-K_{10}-K_{01}+K_{00}).
\end{aligned}
$$
A positive cross-difference means the investments are complements at the measured consequences. Shared staff shortages or required assurance can produce a positive cost cross-difference. Additional release rights may make no change in $G$ while a required data grant is absent. Treat multiplicativity as a stated operating assumption rather than a maturity score. [@brynjolfssonjcurve2021]

Set $N=10{,}000$, $q_0=.60,q_1=.80$, $G_{\rm good}(0)=5.12$ and $G_{\rm good}(1)=5.60$. Architecture costs $6,000$ more, evidence improvement $3,500$ more, and costs are additive. Relative to the existing operating arrangement, architecture alone adds $4,240$. Evidence alone adds $-620$. The pair adds $4,580$. The value of the evidence improvement conditional on upgraded architecture is $340$. The interaction is $960$, equal to $10{,}000(.20)(.48)$. A pilot can evaluate the interventions at the two values of the other capability or establish the mechanism with separately measured conditional performance.

A capability programme can also have serial constraints. If only $B$ calls can be handled, increasing $q$ may merely add unscheduled positive cases, so $qG_{\rm good}(y)$ ceases to describe realized gain. A responsible investment proposal states whose work is freed or replaced, whether authority moves, what other uses can share fixed spending, and which assumption would cancel the next commitment. Employee training or verified reallocation can increase actual response even with the same $q,\alpha,\beta$. Record its costs and observable effects.

![At benchmark cost and gross gain, a viable service needs about 39.1% qualifying coverage. The line applies to the specified basic fallback.](Figures/31-model-coverage.png){width=93% #fig-coverage-cutoff}

## Exercises

**13.1.** Suppose combined operation requires an additional $1,200$ beyond the additive costs in the example. Compute the cross-difference and select the best option among the four.

**13.2.** A verified evidence improvement raises $G_{\rm good}$ by $.40$ and costs $3,500$ annually. Find the minimum state-independent $q$ for it to pay with $N=10{,}000$ and a fixed operating comparator.

**13.3.** A service manager promises that a catalogue and an assistant are complements. Specify a four-arm comparison, a plausible shared resource constraint and what has to be matched across arms.
