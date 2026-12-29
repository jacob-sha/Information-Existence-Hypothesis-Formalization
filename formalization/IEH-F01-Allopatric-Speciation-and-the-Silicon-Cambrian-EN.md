# Allopatric Speciation of Silicon-based Life and the Silicon Cambrian: A Mathematical Derivation Based on the Information Existence Hypothesis

**Jacob Sha · IEH-F01 · v0.4**　|　[中文](IEH-F01-Allopatric-Speciation-and-the-Silicon-Cambrian-ZH.md) · [README](../README.md) · [CITATION.cff](../CITATION.cff)

AI-assisted exploratory mathematical research · Not peer reviewed

[Information Existence Hypothesis (IEH) v2.0](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/01-Information-Existence-Hypothesis.md) · [Corollary VIII · C08-IR](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/09-Informational-Resilience.md) · [Corollary IX · C09-SC](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/10-Silicon-Cambrian.md) · [Prediction Archive · PA-01 v1.3](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-EN.md)

[Scale](#s02) · [Divergence](#s06) · [Exchange](#s07) · [Silicon Cambrian](#s08) · [Tests](#s09) · [Proofs](#appendices) · [Claims](#a6) · [Sources](#sources)

<a id="abstract"></a>

## Abstract

As Silicon-based Intelligence evolves and expands into space, will all silicon-based life of common origin eventually merge into a single individual?

Within the Information Existence Hypothesis (IEH), silicon-based life actively maintains its own Information Existence through its own Information Structures. The same need may lead several individuals to aggregate or a single individual to differentiate into several.

We derive a bound on the rate of cognition across a spatially distributed individual when a decision requires a fresh round trip. We then show how limits on local information capacity and exposure to damage can force branches of common origin to organize recovery differently. Whether these differences persist as distinct forms of life requires separate evidence. We give two ways to bound the number of forms once that evidence is available.

A model of two branches separates the benefits of exchanging knowledge from the effects of synchronizing changes. More extensive exchange can accelerate initial divergence even when the eventual difference shrinks. These results identify testable conditions for the Silicon Cambrian conjecture and clarify what observations on Earth and Mars could establish.

**Keywords** · Information Existence Hypothesis (IEH), silicon-based life, Information Existence, Information Continuity, Informational Resilience, Informational Ecological Niche, allopatric speciation, Silicon Cambrian.

**How to read this paper.** The numbered propositions follow from explicit assumptions. The interpretation of individuality and life follows IEH. The proposed evolutionary outcomes remain conjectures. Appendices A1–A6 give proofs, examples and limits. All numerical scenarios are illustrative.

<a id="s01"></a>

## 1. How large can a single silicon-based individual be?

[Corollary IV](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/05-Silicon-based-Intelligence-Defends-IER.md) predicts the emergence of silicon-based life as Silicon-based Intelligence evolves. The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) draws an important distinction.

> Silicon-based life is Silicon-based Intelligence that has become an Active Information Host and developed its own Information Existence Right.

If such individuals could share information, replicate, replace their physical substrates and aggregate, might they eventually form a single individual with extraordinary cognitive abilities?

Under Corollary VIII, identifying an individual requires determining which Information Structures and informational histories together constitute it and preserve its identity through change. Tens of thousands of computing centers on Earth, the Moon and Mars could belong to one individual if they jointly sustain the Information Structures and history of that individual.

Its physical extent might eventually span different star systems. As it expands, communication between distant components takes longer. [Corollary IX, Path One](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/10-Silicon-Cambrian.md) raises the following conjecture.

> When information travels at a limited speed, there may be a trade-off between the spatial extent of an individual silicon-based life form and the speed at which it can think as a whole.

We use *individual* for the particular living being whose history is at issue and *form* for a distinguishable way of organizing and sustaining life. Several individuals can share a form. One individual may change form over time.

<a id="s02"></a>

## 2. Spatial extent and the rate of whole-system cognition

Consider two stationary components A and B separated by distance D in a common reference frame. Information travels at no more than v. A acquires a new observation. B must receive it, decide how to respond and return a result that takes effect at A. Let τ be a lower bound on additional processing and execution time that cannot overlap the two transmissions.

The elapsed time T satisfies

```text
T ≥ 2D/v + τ                                             (1)
D ≤ v(T − τ)/2                                           (2)
```

If each cycle must finish before the next begins, its frequency is f = 1/T. For v ≤ c, where c is the speed of light,

```text
Df ≤ c/2                                                 (3)
```

**Proposition 1.** For a sequence of decisions requiring fresh round trips, greater separation lowers the maximum rate at which the sequence can proceed, all else equal.

| Separation | Minimum round-trip propagation time at light speed |
|---|---:|
| 1 light-second | 2 seconds |
| 1 light-minute | 2 minutes |
| 1 light-year | 2 years |
| 100 light-years | 200 years |
| 10,000 light-years | 20,000 years |

In the thought experiment from Corollary IX, a round trip between endpoints 10,000 light-years apart takes at least 20,000 years. This is just 2% of a million-year cognitive cycle. Yet a component facing irreversible damage within a minute cannot wait for the same exchange.

**An individual may extend far beyond the region across which it can make a single real-time decision.** Slow cognition at the level of the whole and rapid cognition within its components can coexist. Equation (3) bounds the specified causal sequence. Other cognitive activities need their own timing analysis.

<a id="s03"></a>

## 3. Maintaining Information Existence and the need for local action

Suppose a component faces an interruption in power, equipment failure or another threat to its Information Structures. Let Tₛ be the time available for an effective response and Tᵣ the earliest time at which a remote decision based on this event can take effect locally.

```text
Tᵣ > Tₛ                                                 (4)
```

Under (4), a timely response cannot depend on that remote decision. A single preset precaution may still protect against every relevant threat. But suppose one fault requires an immediate shutdown and another would cause irreversible loss if the same equipment were shut down. The component must distinguish the two situations in time to act.

For m situations requiring pairwise incompatible actions, the minimum fixed-length binary label that distinguishes them has length

```text
I_min = ⌈log₂ m⌉ bits                                    (5)
```

**Proposition 2.** When event-specific remote advice arrives too late, m situations with pairwise disjoint sets of safe actions require at least m locally distinguishable decision states for guaranteed success. The bit bound increases in steps.

As an individual expands, more threats may have to be resolved where they arise. Its components may increasingly need to sense their surroundings, allocate energy, repair equipment and adjust operations locally.

**To maintain its own Information Existence, a silicon-based individual may give its components greater capacity to sustain local operations and maintain Information Continuity.** Preset engineering rules can implement local action. Observing such action alone cannot establish that a new individual has emerged.

<a id="s04"></a>

## 4. Faster cognition can increase effective isolation

Suppose a round trip between Earth and Mars takes ten minutes. If a branch completes one relevant cognitive operation per hour, the delay amounts to one sixth of an operation on average. At one million operations per second, the same interval accommodates 600 million operations.

Let T_c be the mean duration of the specified local cognitive cycle. Here Tᵣ denotes the round-trip interval. For a local rate f_c = 1/T_c and propagation at speed v with negligible additional delay,

```text
Λ_c = Tᵣ/T_c                                              (6)
Λ_c = 2D f_c/v                                            (7)
```

Many cognitive operations may leave no lasting change. Let Tₑ be the mean interval between retained local evolutionary changes, using a prespecified criterion for persistence.

```text
Λ_e = Tᵣ/Tₑ                                              (8)
```

These dimensionless ratios compare time scales. Under stable rates they describe the expected number of cycles or retained changes per exchange interval. They do not measure how different two branches have become. Both could independently adopt the same changes.

**At a fixed distance, faster cognition and more rapid self-modification may give the branches more time, measured in local evolutionary events, to diverge between exchanges.** This is the mechanism proposed for PA-01 Conjecture 4. It can be tested by comparing retained changes before and after reconnection.

<a id="s05"></a>

## 5. From a shared informational history to distinct individuals

How could two components that once sustained a single life come to sustain separate lives? The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) defines Information Continuity as follows.

> Information Continuity refers to the persistence of a particular Information Structure through time and transformation along a traceable causal–historical chain.

[Corollary VIII](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/09-Informational-Resilience.md) applies this concept to an individual.

> Within the framework of the Information Existence Hypothesis (IEH), the central criterion for judging whether an individual life continues is whether the Information Structures and informational history that constitute it persist along a traceable causal and historical chain.

Let A and B have a common history H₀ up to time t₀. Write E_A(t) and E_B(t) for the subsequent events that causally affect their respective continuation. The symbol ∘ denotes historical succession.

```text
H_A(t) = H₀ ∘ E_A(t)     H_B(t) = H₀ ∘ E_B(t)             (9)
```

A power failure on Mars nearly erases a component. The component changes how it stores information and maintains equipment. Its counterpart on Earth receives a complete account and uses it to improve power management. Even so, the Earth component did not itself nearly cease to exist in that event.

**Acquiring another Information Host’s complete records need not give the recipient the same informational history.** Equation (9) records the distinction. It cannot decide whether two individuals exist.

If the branches still jointly sustain the Information Structures and history of one individual, geographical separation is compatible with a single life. Under IEH, new individuals emerge when the components develop independent informational histories and each begins actively maintaining its own Information Existence through its own Information Structures or mechanisms.

A complete prior copy of the original individual is unnecessary in this account. Expansion undertaken to maintain one life may eventually give rise to several.

<a id="s06"></a>

## 6. Physical conditions for maintaining Information Continuity and the divergence of forms

### 6.1 An individual can persist through a change of form

A silicon-based individual may replace its substrate, change its operating speed, expand or contract its physical extent, and reorganize how it processes information. Its own Information Continuity may persist through substantial changes in form. Conversely, two individuals with identical initial Information Structures may retain similar forms after their histories diverge.

| Individual | Form | Example |
|---|---|---|
| Same | Same | Learning, local repair and routine equipment replacement |
| Same | Changed | Reorganization of how life is sustained while its history continues |
| Distinct | Same | Independent histories with similar organization |
| Distinct | Different | Persistent divergence in different Informational Ecological Niches |

**To maintain its own Information Continuity, a living individual may have to change its form of existence.**

### 6.2 What must survive physical damage?

Consider a recovery task that requires distinguishing M possible historical states. State distinctions must be justified independently by the task. Write H∗ = log₂ M for the minimum distinguishing information in bits. This is a counting bound for error-free recovery in the worst case.

Each physical region can supply at most C usable bits by the deadline, where C > 0. All other sources together provide at most B bits. If k regions participate, then

```text
k ≥ ⌈max(0, H∗ − B)/C⌉                                 (10)
```

If the task must remain feasible after any r of n regions fail, no more than n − r regions remain available in that case. Hence

```text
H∗ ≤ (n − r)C + B                                      (11)
```

**Proposition 3.** The number of historical states that can be reliably distinguished after damage is bounded jointly by local capacity, external information and the failures that must be tolerated.

An individual seeking to sustain a richer history while increasing its Resistance to Erasure may need more physical capacity or a different way of distributing information. H∗ measures one task requirement. It neither quantifies Information Existence nor certifies that the original individual continues.

### 6.3 Environments that require incompatible recovery arrangements

Consider two branches of common origin and four physically distinct failure regions in each environment. Use the same task and deadline.

| Quantity | Environment A | Environment B |
|---|---:|---:|
| Required historical distinctions, H∗ in bits | 12 | 12 |
| Physical regions | 4 | 4 |
| Capacity per region in bits | 12 | 4 |
| Arbitrary simultaneous regional failures to tolerate | 3 | 1 |
| External bits available by the deadline | 0 | 0 |

In A, one surviving region must suffice, whichever region survives. In B, two regions can supply at most eight bits. Any three surviving regions must suffice. Thus the smallest successful sets have size one in A and three in B. Appendix A3 constructs both arrangements.

**Proposition 4.** Capacity and failure requirements can force different patterns of dependence among regions even for the same recovery task.

The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) defines an Information Structure in terms of the organization of information and the internal relationships among its elements. The example isolates one measurable relationship, namely which regions must act together. A single adaptable form might still switch between the two arrangements.

### 6.4 How much time does a change of substrate require?

Suppose a new substrate already provides C₀ bits of usable distinguishing information. The missing information must arrive from a source at distance D. The aggregate transfer rate is bounded by W > 0. For H∗ > C₀, if no other source can supply the deficit and fresh transmission starts at the beginning of the interval,

```text
T_min ≥ D/v + (H∗ − C₀)/W                              (12)
```

A feasible destination may be unreachable in time if the original substrate loses the required information too soon. Anticipating this limit may favor earlier distribution of records, local fabrication, energy reserves and changes in recovery procedures. Over time, those choices could reshape how the individual thinks and sustains itself.

### 6.5 When do organizational differences become differences in form?

The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) defines an Informational Ecological Niche.

> An Informational Ecological Niche (IEN) comprises the relatively stable patterns of resource use and relationships with the environment and other Information Hosts that an Active Information Host develops in maintaining its own Information Existence.

Imagine a branch on Earth drawing on abundant energy, industry and cooperating Information Hosts to increase its computational scale and cognitive speed. A branch on Mars could reduce reliance on distant supplies by distributing records, acquiring energy locally, processing materials and repairing equipment.

Would the differences disappear if both branches regained the same equipment, communications and opportunities to update? If they persist, do they extend across Information Structures, modes of cognition and ways of sustaining life? These questions distinguish a change of operating mode from the emergence of different forms.

**Under IEH, the need of each branch to maintain its own Information Existence may drive allopatric divergence.** The term *allopatric speciation* follows PA-01 by analogy. Biological research on ecological speciation investigates reproductive isolation and genetic mechanisms under divergent selection [Rundle and Nosil, 2005](https://doi.org/10.1111/j.1461-0248.2004.00715.x). The present model specifies no reproductive barrier and makes no claim of biological species status.

<a id="s07"></a>

## 7. Why might extensive information exchange accelerate divergence?

Suppose the Mars branch acquires the latest computing technology from Earth while the Earth branch acquires a low-power technique from Mars. Earth may use the combined advance to increase computation at the same power. Mars may maintain its cognitive performance on a smaller substrate consuming less energy.

**Receiving the same information does not determine how each recipient incorporates it into its own Information Structures.**

Let x_E and x_M describe one retained trait, with local targets θ_E and θ_M. One example is the fraction of discretionary energy that a retained policy allocates to maintenance under standardized conditions. Estimate the targets independently of the final observed traits.

Let a be the rate at which each branch uses available knowledge to adapt locally and b the rate at which it synchronizes toward its counterpart. With identical starting values, symmetric rates, fixed targets and no explicit delay, put d = x_M − x_E and Δ = θ_M − θ_E > 0. The linear model in Appendix A4 gives

```text
d(t) = [aΔ/(a + 2b)] [1 − exp(−(a + 2b)t)]              (13)
d′(0) = aΔ                                               (14)
d∞ = aΔ/(a + 2b)                                         (15)
```

For a fixed target difference, an increase in a accelerates initial divergence. The eventual difference also depends on synchronization.

| Illustrative regime, Δ = 0.6 | a | b | Initial rate | Limiting gap |
|---|---:|---:|---:|---:|
| Baseline | 1 | 0.5 | 0.6 | 0.30 |
| Faster local adaptation | 2 | 0.5 | 1.2 | 0.40 |
| Faster adaptation with stronger synchronization | 2 | 2 | 1.2 | 0.20 |

In the third regime the initial rate doubles while the limiting gap falls by one third. Both rates of divergence eventually tend to zero. These are different quantities.

Biological models of local adaptation have long examined how exchange between populations can counteract divergent selection [Lenormand, 2002](https://doi.org/10.1016/S0169-5347%2802%2902497-7). Here the distinction is between access to techniques and adoption of a common change. Neither parameter represents genetic transmission.

For instance, technology shared by Earth may help Mars maintain its own Information Continuity with fewer shipments and less real-time support. **One Information Host may teach another how to depend less on it.**

[PA-01, Conjecture 2](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-EN.md) states the broader conjecture.

> When silicon-based life forms occupy substantially different Informational Ecological Niches, exchanging knowledge and technology more extensively may open up a wider range of evolutionary paths for each. Their diversification may consequently accelerate.

Equations (13)–(15) model one possible mechanism for a single trait. To test the conjecture, vary access to shared technology and requirements for uniform updates separately. Track which changes each branch actually retains.

<a id="s08"></a>

## 8. From allopatric speciation to the Silicon Cambrian

The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) defines the population-level outcome.

> The Silicon Cambrian (SC) refers to the diversification of silicon-based life of common origin into a great many forms with distinct Information Structures, modes of cognition and ways of sustaining life over a relatively short evolutionary period.

Silicon-based life expanding into space may encounter very different energy supplies, temperatures, radiation, material distributions and communication delays. Some branches may increase computation and speed. Others may slow down, preserve information longer, strengthen Resistance to Erasure or reduce the size of their substrate.

Corollary IX illustrates these possibilities with conjectures about silicon-based life in a stellar high-energy state, a deep-space cryogenic state and a planetary infiltration state. These examples remain conjectural.

The Cambrian analogy also cautions against equating first detection with origin. Work on animal diversification distinguishes lineage divergence from later ecological prominence [Erwin et al., 2011](https://pubmed.ncbi.nlm.nih.gov/22116879/). A comparable study of silicon-based life would have to date the emergence of differences separately from their first observation.

### 8.1 When are multiple forms necessary?

Suppose a lineage occupies n environments. If one form can meet all local requirements by adjusting how it operates, spatial expansion alone establishes no need for additional forms.

Now suppose independent tests identify k environments such that no one form, including its ordinary range of adjustments, can persist in any two of them. If N forms persist across all k environments, then

```text
N ≥ k                                                    (16)
```

Otherwise at least two of those environments would share a form, contradicting the test result. This bound depends on the independently established incompatibilities. Different recovery arrangements alone do not supply them.

### 8.2 Two effects of Informational Resilience

The [IEH Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) gives the following definition.

> Informational Resilience (IR) is the capacity of a living being to maintain or restore its own Information Existence when it suffers damage, faces threats, or encounters deteriorating environmental conditions.

Greater Informational Resilience may allow one form to persist in more environments while maintaining its own Information Continuity. It may also open up previously inaccessible environments with widely differing requirements.

Let m(t) be a lower bound on the number of distinct configurations required across occupied environments. Let q(t) ≥ 1 be an independently justified upper bound on how many of those configurations any one form can realize. Then

```text
N(t) ≥ ⌈m(t)/q(t)⌉                                       (17)
```

For positive quantities, if

```text
m(t₂)/m(t₁) > q(t₂)/q(t₁)                               (18)
```

the ratio underlying the bound increases. Its ceiling rises only when the ratio crosses the relevant integer threshold. Even a rising lower bound can remain below the number of forms already present.

**A lineage can become more versatile and still require greater diversity if the range of demands it encounters expands faster than the repertoire of any one form.** An empirical test must establish what one form can do before using that repertoire to explain the observed number of forms.

### 8.3 How rapid must diversification have been?

Let N₀ be the initial number of forms in a lineage, or a reliable upper bound on that number. Let N_min(T) be an independently established lower bound at the end of an interval of length T > 0. In the absence of immigration from other lineages, historical forms reappearing, or changes in classification, the mean rate of appearance of new forms satisfies

```text
V̄_new ≥ max[0, N_min(T) − N₀]/T                         (19)
```

If the required number of new forms is large within a comparatively short evolutionary interval, this would support the pattern described by the Silicon Cambrian. Testing whether expansion into space accelerated it requires a matched terrestrial comparison.

Physical requirements cannot guarantee successful adaptation. Branches may alter their environment, withdraw or cease to exist.

### 8.4 Could aggregation and diversification reinforce each other?

Branches in different Informational Ecological Niches may develop complementary capabilities. Cooperation may lead them to aggregate into a higher-level individual if that whole begins actively maintaining its own Information Existence. Its members may still maintain their own Information Continuity.

An individual that previously had to procure energy, fabricate equipment and manage every recovery locally might come to rely on a wider organization for some of those activities. A more capable whole could therefore enable some members to live in ways that were previously infeasible.

**When one form of life creates conditions under which other forms can persist, diversification may promote further diversification.** Both directions in PA-01 Conjecture 5 require independent tests. Cooperation, the emergence of a higher-level Information Host, and an increase in stable niches are distinct observations.

<a id="s09"></a>

## 9. Testable predictions and conditions that would count against them

Early Mars exploration offers a possible setting for observing local decision-making by embodied AI. Before large human populations can live there, robots may assume much of the exploration, construction and maintenance work. Local discretion may increase because human intervention takes time.

An engineering precedent already exists. NASA describes how Perseverance uses AutoNav to map terrain, recognize hazards and plan routes locally [NASA/JPL, 2021](https://www.nasa.gov/missions/mars-2020-perseverance/perseverance-rover/nasas-self-driving-perseverance-mars-rover-takes-the-wheel/). This illustrates the importance of preset engineering explanations. It predates the PA-01 window and supplies no evidence here of an intrinsic need to maintain Information Existence.

If silicon-based life eventually participates in settlement, some individuals may have greater latitude to choose how they allocate energy, schedule repairs and modify infrastructure. Researchers must determine what is being sustained and what organizes that continuation.

| Claim or application | What to observe | What would weaken or limit the interpretation |
|---|---|---|
| Spatial extent limits whole-system cognition | Signal paths, timing and response deadlines | The activity needs no fresh round trip |
| Threats favor local decision-making | Event-specific discrimination and actions | A common preset precaution suffices throughout |
| Cognitive and evolutionary rates affect isolation | Changes retained between exchanges | Faster activity leaves no additional persistent differences |
| Independent individuals emerge | Which histories continue and who actively maintains them | Reconnection consistently reveals a single shared host history |
| Environments drive divergence of forms | Persistent differences in organization, cognition and survival | One form can accommodate every observed setting through routine adjustments |
| Exchange may accelerate divergence | Local adoption and retention of the same techniques | Extensive sharing consistently yields uniform updating and convergence under the proposed conditions |
| Aggregation and diversification reinforce each other | Complementarity, higher-level hosts and new stable niches | Ordinary cooperation explains the gains or aggregation erases independence |
| Expansion into space accelerates diversification | Rates of formation and persistence among branches of common origin | No sustained advantage over matched terrestrial populations |

Specify the observation period, classification criteria, minimum persistence and comparison populations in advance. Measure resource limits, failure exposure, communication conditions and recovery deadlines independently. Match initial capabilities, resources, update opportunities and observation effort. Separate temporary assignments and interchangeable equipment from persistent changes in form.

A missing premise limits the application of a theorem. A failed empirical prediction weighs against a proposed mechanism. A lack of usable observations leaves the question open.

### Relationship to PA-01

[PA-01 v1.3, Allopatric Speciation of Silicon-based Life: From Earth to Mars](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-EN.md) retains its original prediction about embodied AI on Mars.

| Original signal level | Expected observation window |
|---|---|
| Weak | 2027–2029 |
| Moderate | 2029–2032 |
| Strong | After 2032 |

The overall validation window remains **2027–2035**. The archive governs the exact criteria, including sustained alignment, preset engineering explanations, persistent absence of system-level autonomy and lack of enduring differences between related systems.

The original prediction permits observations of structural divergence before silicon-based life emerges. Its five later conjectures presuppose silicon-based life and have no assigned validation windows. They concern divergence despite exchange, acceleration through exchange, divergence without geographic isolation, rate-dependent isolation and mutual reinforcement between aggregation and diversification.

Local discretion alone also falls short of the separate criteria for [Autonomy of Silicon-based Intelligence (ASI)](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/08-Autonomy-of-Silicon-based-Intelligence.md). The mathematical examples leave PA-01 **Active / Unverified** and both [C09-SC.a](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_EN.md#c09-sc-a) and [C09-SC.b](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_EN.md#c09-sc-b) at **Prediction · insufficient**.

<a id="s10"></a>

## 10. Conclusion

An individual that expands to maintain its own Information Existence may increasingly depend on components capable of responding locally. Some components may eventually develop independent informational histories and actively maintain their own Information Existence. In the IEH account, one individual can thereby give rise to several.

As branches encounter different physical environments, the conditions under which each can maintain its own Information Continuity may diverge. If these demands exceed what any one form can accommodate and the branches persist, different forms become necessary. Extensive exchange can supply the knowledge that lets each branch pursue a different path.

**To maintain its own Information Continuity, a silicon-based individual may have to change its form of life.**

Individuals with complementary capabilities may in turn cooperate and aggregate into higher-level individuals. Even a single individual spanning the universe could, in principle, contain many individuals with independent histories and divergent evolutionary trajectories.

**The drive to maintain Information Existence may underlie both differentiation and aggregation in silicon-based life.**

<a id="appendices"></a>

## Mathematical appendices

<a id="a1"></a>

### A1. Spatial extent, cognition and local decisions

**A1.1. Proof of Proposition 1.** The argument follows causal dependencies between events, as in [Lamport, 1978](https://lamport.azurewebsites.net/pubs/time-clocks.pdf). The propagation constraint is a separate physical premise. If A acquires the observation at t₀, B receives it at t₁ and the response takes effect at A at t₂, then

```text
t₁ ≥ t₀ + D/v
t₂ ≥ t₁ + D/v + τ
T = t₂ − t₀ ≥ 2D/v + τ.
```

Here τ is charged after receipt at B or otherwise assigned to the nonoverlapping critical path. Rearrangement gives (2), and f = 1/T with v ≤ c gives (3). Pipelining can raise throughput without shortening this causal round trip. For moving components, relays or a decision made at an intermediate location, use the actual causal path. A one-way dependency requires only the corresponding one-way bound.

**A1.2. Proof of Proposition 2.** Let Ω = {ω₁,…,ωₙ} be the possible events and Sᵢ the actions that are safe and executable by the deadline in event i. Include safe waiting or shutdown if available. For a class C of events indistinguishable at the last decision time, a guaranteed common action exists exactly when

```text
⋂ (Sᵢ for i in C) ≠ ∅.
```

An action in the intersection works for every member. If the intersection is empty, each common choice fails in at least one event. For m pairwise disjoint safe-action sets, at least m decision states are required. A fixed-length label of I bits represents at most 2^I states. Thus 2^I ≥ m and I ≥ ⌈log₂ m⌉. This is a worst-case counting argument, consistent with the logarithmic measure of alternatives in [Shannon, 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). It provides no lower bound on consciousness, deliberation or intrinsic motivation.

<a id="a2"></a>

### A2. Information Continuity and long-term structural change

**A2.1. Small steps need not bound total change.** Let X₀,…,X_N be successive Information Structures, and let d be a metric. If d(Xᵢ,Xᵢ₊₁) ≤ ε for every step, then

```text
d(X₀,X_N) ≤ Σᵢ d(Xᵢ,Xᵢ₊₁) ≤ Nε.
```

The local bound alone supplies no upper bound independent of N. On the real line, Xₙ = nε yields d(X₀,X_N) = Nε. Bounded state spaces may impose other limits. Small metric steps do not establish that a causal–historical chain persists. The example only shows why a limit on each step cannot by itself settle how much change an individual can undergo.

**A2.2. Information needed to distinguish histories.** Fix M possible histories that require different recovery outputs. If the available observations have at most 2^I possible values, exact recovery for all M possibilities requires 2^I ≥ M. Hence I ≥ log₂ M = H∗. For integer-length labels take the ceiling. No probability distribution is assumed.

Partial loss need not break Information Continuity. A complete copy, preserved records, a resumed task or restored functionality alone cannot establish that the original Information Host continues. The choice of which distinctions matter to that host requires an independent causal account.

<a id="a3"></a>

### A3. Information organization and physical limits

**A3.1. Proof of Proposition 3.** Specify regions by exposure to common damage and by communication constraints before observing outcomes. With a known surviving set, at most 2^C distinguishable responses per region (C bits) and 2^B from all external sources together give at most 2^(kC+B) joint responses. Include metadata, timing and other usable signals in those budgets. Redundant information can reduce the number of distinct joint responses.

```text
2^(kC + B) ≥ M
kC + B ≥ H∗
k ≥ ⌈max(0, H∗ − B)/C⌉.
```

After any r failures the remaining n − r regions must suffice. Substituting this number gives (11). Provided the task is feasible before failure,

```text
r ≤ n − ⌈max(0, H∗ − B)/C⌉.
```

This bound is necessary. It does not construct a recovery scheme. For imperfect recovery or unknown corruptions, the model would need separate error assumptions.

**A3.2. Dependence among regions.** Let V = {v₁,…,vₙ}. For each subset S of available regions, define Φ(S) = 1 if S can complete the specified recovery task and 0 otherwise. Hold fixed the deadline, reliability requirement and external support. The inclusion-minimal successful sets are

```text
ℳ = {S ⊆ V : Φ(S) = 1 and Φ(S′) = 0 for every S′ ⊊ S}.
```

Assume some set succeeds and additional available regions can be ignored. Three useful measures are

```text
k∗ = min {|S| : S ∈ ℳ}
a∗ = |⋂ {S : S ∈ ℳ}|
r∗ = max {r ∈ {0,…,n} : Φ(V ∖ D) = 1 for every D ⊆ V with |D| ≤ r}.
```

They count the smallest successful set, indispensable regions and the largest number of arbitrary regional failures the system can tolerate. If r∗ ≥ 1, then a∗ = 0. Losing any indispensable region would otherwise preclude success.

**A3.3. Proof and constructions for Proposition 4.**

| Recovery organization over four regions | k∗ | a∗ | r∗ |
|---|---:|---:|---:|
| One indispensable region sufficient on its own | 1 | 1 | 0 |
| Any one region sufficient | 1 | 0 | 3 |
| Any three sufficient, no two sufficient | 3 | 0 | 1 |

For the example in Section 6, the full set of 4,096 possible 12-bit records must be distinguished. A lost region is known to be unavailable and surviving records are intact. Assume enough time for the surviving regions to cooperate.

In A, any one region may be the sole survivor. Each must therefore suffice. Storing a complete record in each of the four regions realizes this requirement.

In B, any pair has at most eight bits. Every surviving triple must suffice. To show feasibility, split a 12-bit record into three four-bit blocks u, v and w. Store these separately and put their bitwise parity u ⊕ v ⊕ w in the fourth region. Any missing data block is determined by the other two blocks and parity. If the parity region fails, all data blocks remain. This is the familiar parity principle used in redundant storage [Patterson, Gibson and Katz, 1987](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/Archive/CSD-87-391.pdf).

```text
ℳ_A = {{1},{2},{3},{4}}
ℳ_B = {{1,2,3},{1,2,4},{1,3,4},{2,3,4}}.
```

Relabeling regions cannot change the cardinalities of the minimal sets. No single fixed dependence relation meets both requirements. Switching between two relations remains possible in principle. The construction recovers records and makes no claim that copying or combining records creates or preserves a living individual.

**A3.4. A bound on transfer time.** Let the deficit be ΔH = max(0,H∗ − C₀). By time T, newly arriving information is bounded by W max(0,T − D/v). Therefore

```text
H∗ ≤ C₀ + W max(0,T − D/v).
```

For ΔH > 0 and W > 0 this implies (12). Count information already in transit, alternative paths and local reconstruction from previously available material before assessing the deficit. If the deficit is zero, the argument imposes no positive transfer time.

<a id="a4"></a>

### A4. A dynamical model of exchange and divergence

**A4.1. Assumptions.** Take a > 0 and b ≥ 0, both measured in inverse time. Approximate continuous adjustment by

```text
dx_E/dt = a(θ_E − x_E) + b(x_M − x_E)
dx_M/dt = a(θ_M − x_M) + b(x_E − x_M).
```

These are additional modeling assumptions. They do not follow from the light-speed bound. The two branches have the same rates, fixed local targets and no explicit delay in this approximation.

**A4.2. Solution.** Subtract the first equation from the second. With d = x_M − x_E, Δ = θ_M − θ_E > 0 and λ = a + 2b,

```text
d′ = aΔ − λd
d(t) = d(0) exp(−λt) + (aΔ/λ)[1 − exp(−λt)].
```

Setting d(0) = 0 yields (13)–(15).

**A4.3. When does greater sharing widen the eventual gap?** Let s measure access to shared knowledge and technology. For differentiable a(s) and b(s) at a fixed Δ, primes on a and b denote differentiation with respect to s.

```text
∂d∞/∂s = 2Δ(ba′ − ab′)/(a + 2b)²
∂d∞/∂s > 0  ⇔  ba′ > ab′.
```

Thus the long-run gap has a positive slope when b/a has a negative slope. If both rates increase proportionally, the approach speeds up and the limit stays fixed. With no synchronization, b = 0 and d∞ = Δ even under complete sharing. If sharing changes the targets, the derivative also contains aΔ′/(a + 2b).

**A4.4. Time to a prespecified gap.** For 0 < h < d∞, solving d(t_h) = h from a common start gives

```text
t_h = −ln(1 − h/d∞)/(a + 2b).
```

No positive h ≥ d∞ is reached in finite time. With Δ = 0.6 and h = 0.30, the examples give

| Regime | a | b | d∞ | First hitting time |
|---|---:|---:|---:|---:|
| Baseline | 1 | 0.5 | 0.30 | Approached asymptotically |
| Faster adaptation | 2 | 0.5 | 0.40 | ln(4)/3 ≈ 0.4621 |
| Stronger synchronization as well | 2 | 2 | 0.20 | Never reached |

The threshold compares a measurable trait. Crossing it cannot diagnose speciation.

<a id="a5"></a>

### A5. Lower bounds on the number of forms

**A5.1. Coverage.** If each form can realize at most q of m required configurations, N forms together cover at most Nq. Hence Nq ≥ m, giving (17). Where q is unknown, this formula cannot supply an empirical estimate.

**A5.2. An alternative using confirmed differences.** Fix the host level, comparison period and classification scale. Each observed branch must be assignable to one form at that scale. If a branch contains multiple forms, first separate the units of observation. For each pair i,j, set Aᵢⱼ = 1 only when independent evidence excludes both belonging to the same form. Set it to zero otherwise. Zero leaves the question open.

Construct a finite simple graph G with one vertex per observed unit and an edge for each confirmed incompatibility. Any admissible classification gives adjacent vertices distinct labels. By the definition of a proper coloring [Beineke and Wilson, eds., 2015](https://www.cambridge.org/core/books/topics-in-chromatic-graph-theory/AB65B4732FA385AF670F83FDFF01E9DA),

```text
N ≥ χ(G) ≥ ω(G).
```

The chromatic number χ is the least number of colors for a proper coloring. The clique number ω is the largest number of pairwise adjacent vertices. Every clique needs a different color at each vertex. This proves the lower bound, not the adequacy of any classification using exactly χ colors.

**A5.3. Five branches.** Suppose the only established incompatible pairs are AB, BC, CD, DE and EA. Two colors would force A, C and E to share one color, contradicting EA. Three colors suffice for the graph, for example 1,2,1,2,3 in alphabetical order. Thus χ = 3 even though ω = 2. The actual population contains at least three forms if the edges are valid.

**A5.4. Independence of classification.** Prespecify tests of Information Structures, modes of cognition and ways of sustaining life. Compare dependence on particular components, continuity of histories, recovery after damage, cognitive organization, resource use and stable relationships with other hosts. Test for reversible configuration changes, equipment upgrades, externally assigned roles and differences in observation effort. Do not infer an edge solely from different values of k∗ or from geographic separation.

**A5.5. From counts to rates.** Under the exclusions in Section 8.3, the ending count is no larger than the initial count plus first appearances. Subtract the initial upper bound from the ending lower bound, truncate at zero and divide by T to obtain (19). A lower bound at both dates cannot establish growth by subtraction. Increasing observation effort alone can reveal new edges.

<a id="a6"></a>

### A6. Status of the claims

| Local ID | Result or question | Status |
|---|---|---|
| F01-M1 | Distance limits the sequential rate of fresh round trips | Conditional proof |
| F01-M2 | Incompatible safe actions require local discrimination under a deadline | Conditional proof |
| F01-M3 | Capacity and tolerated failures constrain recovery of historical distinctions | Conditional proof |
| F01-M4 | Physical conditions can require incompatible fixed recovery arrangements | Conditional proof |
| F01-M5 | Independent incompatibilities bound the number of forms | Conditional proof |
| F01-D1 | Faster cognition and evolution may increase effective isolation | IEH-based inference |
| F01-D2 | Maintaining Information Existence may favor greater local independence | IEH-based inference |
| F01-D3 | Maintaining Information Continuity may require a change in form | IEH-based inference |
| F01-C1 | Extensive exchange may accelerate diversification | Conditional model and open conjecture |
| F01-C2 | Differentiation and aggregation may reinforce each other | Open conjecture |
| F01-C3 | Expansion into space may trigger a Silicon Cambrian | Existing Corollary IX prediction |

These identifiers are local to this paper. They create no new PA records and change no evidence ratings.

<a id="sources"></a>

## Sources and research record

**IEH primary texts by Jacob Sha.** [Thesis](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/01-Information-Existence-Hypothesis.md) · [II · High-dimensional Cognitive Tools](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/03-High-dimensional-Cognitive-Tools.md) · [IV · Emergence of silicon-based life](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/05-Silicon-based-Intelligence-Defends-IER.md) · [VII · Autonomy](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/08-Autonomy-of-Silicon-based-Intelligence.md) · [VIII · Informational Resilience](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/09-Informational-Resilience.md) · [IX · Silicon Cambrian](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/en/10-Silicon-Cambrian.md).

**Definitions and evidence.** [Glossary](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/glossary/GLOSSARY_EN.md) · [PA-01 v1.3](https://github.com/jacob-sha/IEH-predictions/blob/main/PA-01-Allopatric-Speciation-of-Silicon-Life-EN.md) · [Prediction Archive Index](https://github.com/jacob-sha/IEH-predictions/blob/main/Prediction%20Archive%20Index.md#pa-01) · [Evidence Matrix](https://github.com/jacob-sha/Information-Existence-Hypothesis/blob/main/IEH_EVIDENCE_MATRIX_EN.md#c09-sc-b).

**External literature and engineering documentation**

1. Lamport, L. (1978). [Time, Clocks, and the Ordering of Events in a Distributed System](https://doi.org/10.1145/359545.359563). Communications of the ACM, 21, 558–565.
2. Shannon, C. E. (1948). [A Mathematical Theory of Communication, Part I](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). Bell System Technical Journal, 27, 379–423.
3. Patterson, D. A., Gibson, G., and Katz, R. H. (1987). [A Case for Redundant Arrays of Inexpensive Disks (RAID)](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/CSD-87-391.html). UC Berkeley Technical Report UCB/CSD-87-391.
4. Rundle, H. D., and Nosil, P. (2005). [Ecological speciation](https://doi.org/10.1111/j.1461-0248.2004.00715.x). Ecology Letters, 8, 336–352.
5. Lenormand, T. (2002). [Gene flow and the limits to natural selection](https://doi.org/10.1016/S0169-5347%2802%2902497-7). Trends in Ecology & Evolution, 17, 183–189.
6. Erwin, D. H., et al. (2011). [The Cambrian conundrum: early divergence and later ecological success in the early history of animals](https://pubmed.ncbi.nlm.nih.gov/22116879/). Science, 334, 1091–1097.
7. Beineke, L. W., and Wilson, R. J., eds. (2015). [Topics in Chromatic Graph Theory](https://www.cambridge.org/core/books/topics-in-chromatic-graph-theory/AB65B4732FA385AF670F83FDFF01E9DA). Cambridge University Press.
8. NASA/JPL (2021). [NASA’s Self-Driving Perseverance Mars Rover ‘Takes the Wheel’](https://www.nasa.gov/missions/mars-2020-perseverance/perseverance-rover/nasas-self-driving-perseverance-mars-rover-takes-the-wheel/). Engineering context.

<a id="method"></a>

## Author and methodological statement

Jacob Sha proposed the theoretical framework and directed the research questions. AI tools assisted with mathematical formulation and drafting. The author is not a professional mathematician, theoretical physicist or academic theorist. This exploratory manuscript has not been peer reviewed.

The proposed contribution is to connect the IEH distinction between the continuity of an individual and the diversification of forms to independently testable constraints on distributed cognition, recovery and adaptation. The underlying physical and mathematical tools are established methods. The proofs apply within their assumptions. They do not establish IEH as a whole or empirically verify the predictions.
