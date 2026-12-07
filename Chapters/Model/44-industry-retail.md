# Applications in Industry and Retail {#ch-industry-retail}

A warehouse chooses stock before uncertain demand. An additional unit helps if demand otherwise exhausts what it holds. This is the same decision threshold in an industry setting.

## Derive the ordering rule from an incremental action

Let $D$ be integer demand and $Q$ current planned quantity. The extra action $a=1$ increases stock to $Q+1$. An avoided shortage is worth $C_u$ and an extra leftover costs $C_o$. Let $\theta=\mathbf1\{D>Q\}$. Relative to $Q$, the incremental value is
$$
C_u\theta-C_o(1-\theta)=(C_u+C_o)\theta-C_o.
$$
Thus $V=C_u+C_o$, $c=C_o$, and taking one more unit is justified when $\Pr(D>Q)>C_o/(C_u+C_o)$ given the known conditions. For linear costs and nonnegative quantity, the marginal gain decreases with $Q$. An optimal integer order is the smallest $Q$ for which $\Pr(D\le Q)\ge C_u/(C_u+C_o)$, with ties allowing adjacent optima where probabilities make the marginal change zero. [@arrow1951]

For probabilities $.15,.30,.35,.20$ at demands $0,1,2,3$ and $C_u=40,C_o=15$, the cumulative values are $.15,.45,.80,1$. Target is $40/55\simeq.7273$, so $Q=2$. Expected cost at two is $15[2(.15)+.30]+40(.20)=17$. At three, cost is $15[3(.15)+2(.30)+.35]=21$. A supply limit, substitution or shared capacity changes the set of allowable increments. A projected stock record also needs timing and units compatible with the real beginning inventory.

## Evidence when sales are censored

Under lost sales and availability $Q$, observed sales are $\min(D,Q)$. A sale count of $Q$ establishes $D\ge Q$. It does not distinguish demand $Q$ from a shortage. The $p_s$ relevant to the next unit can be severely understated if a product records sales alone as demand. A trial can vary inventory in carefully scoped stores, examine unserved requests and test through comparable lead times. Forecasting only on fully served periods can select narrow conditions. Compare with simple forecasts at actual origin and horizon, count lead-time demand and review service by location. [@hyndman2021]

Retail, supplier and inventory systems observe different events. Batching or strategic procurement can amplify order variation relative to point demand. With demand values 98, 102, 98, 102 and orders 80, 120, 80, 120, the variance ratio under a common denominator is $400/4=100$ despite equal total orders and demand. Governed exchange can improve useful evidence, and price, order-size and supplier terms still affect actual incentives. [@bullwhip1997]

## Exercises

**44.1.** In the same demand table set $C_u=35,C_o=55$. Find $Q$ and its expected cost. Compare with $Q=2$.

**44.2.** In 3,000 eligible replenishments the prior is $\Pr(D>Q)=.25$. An experiment is usable for $.70$ independently of state and the result. Among usable signals the positive fraction is $.40$, with posteriors $.40$ and $.15$ on positives and negatives. At $C_u=40,C_o=15$, compute the incremental gain of ordering an extra unit on a positive. What annual evidence cost can the experiment support when missing results use the prior?

**44.3.** A site only records sales on days where its system was open. Give evidence requirements for learning the lead-time distribution and interpreting the resulting $p_s$.
