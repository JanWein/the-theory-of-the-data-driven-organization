# Causal Inference Across Settings {#ch-causal-transport}

A rollout region has more assisted notices than the region where the contact experiment ran. Even with the same economics of a repeat request, $G$ can change because evidence quality, treatment effect and case mix differ. Let $j$ index prespecified strata whose membership is available before the decision. Let $w_j$ be the target eligible-case share and $r_j=\Pr(S=+\mid j)$ under the proposed route. A policy supported only on positives has

$$
G_{\rm target}=\sum_j w_j r_j \,[L_j\tau_j(+)-c_j]^+
$$

under unrestricted positive-class action, stable stratum-specific causal effects and consistent costs and delivery. A group constraint or shared capacity changes the optimization. Multiply by $N$ and account for $K$ under target operation. [@pearl2009; @hernanrobins2020]

## Worked transfer and an unsupported stratum

Assume positive rates are $.20$ in a web stratum and $.40$ in an assisted stratum. A controlled study gives $\tau_{\rm web}(+)=.06$ and $\tau_{\rm assisted}(+)=.14$, with $L=200,c=12$. The web conditional gain is zero and assisted gain is 16. The study mix of $.75/.25$ yields $G=.25(.40)(16)=1.60$. A target mix of $.30/.70$ yields $4.48$ per eligible notice under stable effects. Directly using the study result underprices the assisted-region service in this example. If the region adds a stratum with no evidence, report a bound or use the comparator on it. Extrapolation requires a new assumption. If the outcome definition or interpretation of the signal changes within an apparently shared stratum, weighting the rows cannot correct that problem.

Causal graphs help locate such failures. If channel affects both receipt visibility and completion, comparing actions conditional on that pre-action variable can help when it blocks confounding under the identification assumptions. Conditioning on a post-action verification step that both severity and the call affect can instead open a noncausal path. Publication time and membership before action are substantive design facts. [@pearl2009]

## Other sources of variation

Suppose a pilot office's rate moves from $.34$ to $.24$ and a comparison office's rate from $.32$ to $.28$. Under a common trend for untreated outcomes, no anticipation, comparable composition and appropriate exposure, before-after differencing gives a causal reduction of $.06$. The pilot alone fell by $.10$. Policies that affect adoption dates can require cohort-specific estimation instead of a single pooled coefficient. A cutoff design estimates a local contrast at a threshold when potential outcomes vary smoothly and assignment is not manipulated there. Neither design by itself establishes target transport away from the studied populations and conditions. One can give $G$ a local population index until further evidence is available. [@callawaysantanna2021; @lee2010]

## Exercises

**7.1.** Change the target mix to $.60/.40$ web/assisted and hold the running two-stratum assumptions. Compute $G$ and $W$ at $N=10{,}000,F=12{,}000,k=.80$.

**7.2.** Twenty percent of a target is from a new stratum with $r=.40$ and a causal reduction bounded by $0$ and $.10$. The other 80% follow the previous target with $G=4.48$. Bound value before incremental program costs under the best stratum policy if that bound is all the information available about the new effect. What can be earned by using ordinary handling for the new stratum?

**7.3.** A new interpretation of “positive” is introduced at the pilot office at the same time as the treatment. Explain which causal or transport assumption it challenges and give one comparison to test the mechanism.
