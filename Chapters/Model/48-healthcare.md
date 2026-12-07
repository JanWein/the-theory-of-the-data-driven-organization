# Applications in Healthcare Operations {#ch-healthcare}

A health operations team can add a shift in case a service window is overloaded. This is a scheduling decision. Clinical priorities and the right to particular care are separate inputs determined by appropriate authorities.

## A useful forecast moves staffing

Demand $D$ is 20 on ordinary days and 40 on high days, with $p=.40$ high. Current capacity is 24, and an extra shift raises it to 36. If unmet demand costs $90$ per appointment, avoided cost is
$$
90\big[(D-24)^+-(D-36)^+\big]
=1{,}080\,\mathbf 1\{D=40\}.
$$
The shift costs $250$. The common action rule staffs when $p_s>250/1,080$. With no forecast the best policy adds a shift, earning $.40(1,080)-250=182$ per day. At high demand even the extra shift leaves a shortfall of four. A hard requirement to cover all necessary demand would require a feasible option beyond this pair.

Use forecast sensitivity $.80$ and false-positive fraction $.10$. True and false positive masses are $.32,.06$. Total unconditional positive contribution is $.32(830)-.06(250)=250.60$. A negative forecast has contribution $.08(830)-.54(250)=-68.60$. Then the gross improvement from acting on the qualified forecast over the already optimal basic plan is $68.60$ per day, with equal legitimate outcomes and staffing available. If the forecast is unavailable or late, continuing the already planned shift protects the $G_0$ comparison. Reducing the number of shifts under this design needs evidence that shortfall safeguards remain satisfied. [@hyndman2021; @damschroder2022]

## Scope of the evidence

Observed appointments may omit people unable to book. “Attended” and “referred” are different events from different services, and financial spending is an imperfect proxy for need. Keep identity, provenance, period, services and predictions separate. A governed interoperability pathway can communicate records and their derivation. It needs separate authority for provision, scheduling analysis and applicable secondary use. Cross-site validation should compare whether actions remain timely and feasible and where they displace ordinary work. Review who can contest or reinterpret a record. [@hl7fhirr5; @euehds; @obermeyer2019]

## Exercises

**48.1.** If the shift instead costs $380$, compute best uninformed value and best forecast value under the same evidence probabilities.

**48.2.** At the original $250$ shift cost, when only $.75$ of forecasts are timely and the old uninformed policy remains the fallback, how much can the team pay per eligible day at break-even?

**48.3.** A shift increases total throughput but priority patients wait longer. Give an institutional constraint and scoped outcome comparison within which the capacity calculation may be used.
