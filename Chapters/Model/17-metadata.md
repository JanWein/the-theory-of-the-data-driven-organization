# Metadata, Catalogs, and Interoperability {#ch-metadata}

A product can be valid and remain economically invisible. To use the intended evidence, a consumer must find it, obtain an authorized route and select an applicable version. Let $D$ indicate discovery, $A$ successful lawful access and $M$ semantically correct selection by the deadline. The chain rule gives

$$
q=\Pr(D)\Pr(A\mid D)\Pr(M\mid D,A).
$$

No independence among the three events is required. Multiplying $q$ by the usual gross value also assumes successful selection has the same state and signal distribution specified for the benchmark, and failures use ordinary handling. Unsupported use of the wrong product can instead alter $\ell_\theta(s)$ or induce an incorrect action. [@olesen2023; @w3cdcat; @w3cprov]

## Value one margin at a time

At discovery rate $.60$, lawful access conditional on discovery $.80$, and correct timely use conditional on both $.90$, $q=.432$. A catalogue and terminology improvement increases discovery to $.80$ with later rates unchanged. Coverage becomes $.576$. On 10,000 benchmark notices, annual extra gross gain is $10,000(.144)(5.12)=7,372.80$. If data stewardship, indexing and support add $6,000$ of resource cost, net gain is $1,372.80$. A higher discovery rate has smaller value when access queues block most lawful users. At access rate $.40$, improving only discovery earns $3,686.40$ versus the same resource cost.

An enterprise catalogue records owners, versions, meanings, time scope, provenance, service status and a route to request use. Some metadata may require its own access rule. A test can distinguish finding a project by name from successfully obtaining the correct current answer under a particular role. DCAT can describe catalogue entries, a shared vocabulary can give accepted terms, and shape checks can specify mandatory attributes. Successful schema validation establishes structural conformance. The mapping between the validated entry and a true decision remains a separate empirical claim. [@w3cdcat; @w3cskos; @w3cshacl2017]

## An access experiment

Suppose a redesigned index finds many additional products for users with restricted roles. They can still lack authority for those particular products. Test at the authorized purpose and role, including discovery of a safe description and a prohibited request. Check which discoveries are new useful opportunities. Both error rates and a correct stop have economic consequences. If a reader confidently selects a stale rule, separate its payoff from an ordinary fallback before comparing $W$. Decommissioned entries can direct searches to a certified successor and preserve a dated description for historical review.

## Exercises

**17.1.** Starting from the original three factors, raise authorized access from $.80$ to $.90$ without changing discovery or correct use. Find the maximum annual increment to $K$ under benchmark $N=10{,}000$ and $G_{\rm good}=5.12$.

**17.2.** Run the new discovery UI at $.80$. Authorized and qualified factors remain $.80$ and $.90$ in one population. In another the qualified factor falls to $.60$. If each population has equal volume and common gain, compare aggregate coverage with the original $.432$ and value the improvement annually.

**17.3.** A catalogue search study sends one query per known product name. Explain which probability its outcome can inform and design one useful extra test of deployable scope.
