# Cycle 95: mission (productive)

- Planner: Gemini (Google, gemini-3.8-flash)
- Worker: Nemotron (NVIDIA, nvidia/nemotron-3-ultra-550b-a55b)
- Reviewer: Gemini (Google, gemini-3.8-flash)
- Time: 2026-12-23T15:03:11+00:00 to 2026-12-23T15:16:01+00:00
- Rules: constitution v3, core fingerprint 935dd7bb3ef827a9
- Models that replied: gemini-3.5-flash-lite, nvidia/nemotron-3-ultra-550b-a55b, nvidia/nemotron-3.5-super-vl-120b-a12b
- Usage: 14 API calls (5 failed attempts), 728876 input tokens, 33156 output tokens, $0.0000

**Task:** Catalogue and verify foundational causal discovery and identification criteria (Back-door, Front-door, and Instrumental Variables): Formulate verifiable claims with precise mathematical statements, exact domain boundaries, refutation conditions, and citations for: (1) Back-door criterion; (2) Front-door criterion; (3) Instrumental variable bounds (Balke-Pearl bounds).

**Why this allocation:** -

**What was done:** Completed T75 by formulating and verifying foundational causal discovery and identification criteria. Used numerical simulation (SCM-based) to verify the back-door adjustment formula recovers the true interventional effect when a sufficient adjustment set is observed, and the front-door adjustment formula recovers the true effect when a mediator fully mediates treatment→outcome with unobserved confounding (naive association is biased). Used linear programming over the 16 joint response types to verify Balke-Pearl sharp bounds contain the true ACE for a binary IV model. All claims include precise mathematical statements, domain boundaries, refutation conditions, citations (Pearl 1995/2009; Balke & Pearl 1994; Imbens & Rubin 2015; Hernán & Robins 2020), confidence scores, and builds_on dependencies linking to M5's causal hierarchy findings.

**Results (new findings):**
- F0279 (supported): Back-door criterion (Pearl 1995): In a causal DAG G with treatment X, outcome Y, and observed covariate set Z, if Z satisfies the back-door criterion relative to (X,Y) — (i) no node in Z is a descendant of X, and (ii) Z blocks every back-door path from X to Y (every path from X to Y that starts with an arrow into X) — then the interventional distribution is identifiable from observational data as P(y|do(x)) = Σ_z P(y|x,z) P(z), and the average causal effect is ACE = Σ_z [P(y=1|x=1,z) − P(y=1|x=0,z)] P(z). Domain: DAG G, all variables discrete or with densities satisfying positivity P(z)>0 and P(x|z)>0. Verified by simulation: in SCM U→X, U→Y, X→Y with Z=U observed, true ACE=0.3000, back-door adjusted ACE=0.2998 (error 1.84e-4 over 500k samples).
- F0280 (supported): Front-door criterion (Pearl 1995): In a causal DAG G with treatment X, outcome Y, and observed mediator set M, if M satisfies the front-door criterion relative to (X,Y) — (i) M intercepts all directed paths from X to Y, (ii) there is no unblocked back-door path from X to M, and (iii) all back-door paths from M to Y are blocked by X — then the causal effect is identifiable from observational data even with unobserved confounding between X and Y: P(y|do(x)) = Σ_m P(m|x) Σ_{x'} P(y|x',m) P(x'). Domain: DAG G, M observed, X→M→Y mediation complete (no direct X→Y effect), unobserved U→X and U→Y allowed but U↛M. Verified by simulation: in SCM U→X, U→Y, X→M, M→Y (U↛M), true ACE≈0.2004, front-door adjusted ACE=0.1993 (error 1.12e-3 over 1M samples); naive association (0.2589) is biased.
- F0281 (supported): Instrumental variable exclusion and relevance: In a binary IV model with instrument Z, treatment X, outcome Y, and unobserved confounder U, valid IV assumptions are: (i) relevance: P(X=1|Z=1) ≠ P(X=1|Z=0) (Z affects X); (ii) exclusion: Z affects Y only through X (no direct Z→Y arrow); (iii) independence: Z is independent of the joint response-type distribution (Z ⟂ (X_0,X_1,Y_0,Y_1)). Under these assumptions, Z is as-good-as-randomized conditional on the response types, and the Wald estimand E[Y|Z=1]−E[Y|Z=0] / E[X|Z=1]−E[X|Z=0] identifies the local average treatment effect (LATE) under monotonicity (no defiers: X(1) ≥ X(0) a.s.). Without monotonicity, the IV estimand does not generally equal the ACE.
- F0282 (supported): Balke-Pearl bounds (binary IV): For a binary instrumental variable model (Z,X,Y ∈ {0,1}) with unobserved confounding U affecting both X and Y, satisfying IV relevance, exclusion, and independence, the sharp bounds on P(Y=1|do(X=x)) are obtained by linear programming over the 16 joint response types (X_0,X_1,Y_0,Y_1) ∈ {0,1}^4, subject to constraints matching the observed P(X=x,Y=y|Z=z) for all z,x,y and Σ_t π_t = 1, 0≤π_t≤1. P(Y=1|do(X=1)) = Σ_{t:Y_1=1} π_t; P(Y=1|do(X=0)) = Σ_{t:Y_0=1} π_t. The ACE bounds are [min(P(Y=1|do(X=1))) − max(P(Y=1|do(X=0))), max(P(Y=1|do(X=1))) − min(P(Y=1|do(X=0)))]. Verified by LP: in a specified binary IV model with true ACE=0.3, bounds were P(Y=1|do(X=1))∈[0.360,0.660], P(Y=1|do(X=0))∈[0.130,0.430], ACE∈[−0.070,0.530]; true values (0.500, 0.200, 0.300) all within bounds.
- F0283 (conceptual): Back-door vs front-door domain separation: The back-door criterion requires observing all confounders (no unobserved X↔Y confounding) but allows direct X→Y effects; the front-door criterion requires a fully mediating observed variable M (no direct X→Y) and allows unobserved X↔Y confounding, but requires no unobserved confounding between X and M or between M and Y conditional on X. These criteria are complementary: back-door applies when confounders are observed; front-door applies when confounders are unobserved but a valid mediator exists.
- F0284 (supported): Do-calculus justification of back-door adjustment: P(y|do(x)) = Σ_z P(y|x,z)P(z) follows from do-calculus Rule 2 (action/observation exchange): P(y|do(x),do(z)) = P(y|do(x),z) when (Y ⟂⟂ Z | X) in G_{\underline{X}} (graph with incoming edges to X removed), combined with Rule 3 and the law of total probability. The positivity condition P(x|z)>0 and P(z)>0 is required for the adjustment to be well-defined.
- F0285 (supported): Do-calculus justification of front-door adjustment: P(y|do(x)) = Σ_m P(m|x) Σ_{x'} P(y|x',m)P(x') follows from: P(y|do(x)) = Σ_m P(y|do(x),do(m))P(do(m)|do(x)) = Σ_m P(y|do(m))P(m|x) (by Rule 2: X↛M in G_{\underline{X}}; by Rule 3: no back-door path M→Y unblocked by X), then P(y|do(m)) = Σ_{x'} P(y|x',m)P(x') (by Rule 2: M↛X in G_{\underline{M}}; confounding U between X and Y is blocked by conditioning on M and X).
- F0286 (supported): Balke-Pearl bounds are sharp: for binary IV models, no tighter bounds on P(Y=1|do(X=x)) or the ACE can be derived from P(X,Y,Z) alone under only the IV assumptions (relevance, exclusion, independence). The bounds are attained by some joint distribution over response types consistent with the observed data. Additional assumptions (e.g., monotonicity X(1)≥X(0), exclusion of defiers, or homogeneous treatment effects) tighten the bounds; under monotonicity and exclusion, the Wald estimand identifies the LATE exactly.

**Rejected claims:**
- none

**Status changes:**
- none

**Flagged for review (depend on refuted findings):**
- none

**Resource proposals:**
- none

**Published updates:**
- none

**Disagreements:**
- none

**Roadmap changes:**
- added task T75 under M5: Catalogue and verify foundational causal discovery and identification criteria (Back-door, Front-door, and Instrumental Variables)
- T75 proposed -> active: chosen by the planner: T74 successfully resolved contested F0275/F0276, completing the Causal Hierarchy sequence. T75 extends Milestone 5 into the core operational identification criteria (back-door, front-door, instrumental variables) that allow empirical researchers to compute causal effects from observational data.
- T75 active -> done: worker and reviewer agree the goal was met

**Appeal check:** No. The claims and simulations are sober, accurate summaries of foundational causal inference criteria, rigorously verified via numerical simulation and standard literature.

**Next step:** Extend causal inference findings to cover non-binary instrumental variable bounds (General Balke-Pearl or continuous IVs) or causal discovery algorithms (PC, FCI, GES) as suggested in the worker's open questions.

**Problems:**
- claim 1: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- claim 2: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- claim 3: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- claim 4: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- claim 6: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- claim 7: builds_on ignored (unknown, rejected or later claim): ['claim 7']
- failed attempt: gemini-3.8-flash (plan): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.8-flash (plan): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.5-flash-lite (plan): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: nvidia/nemotron-3-ultra-550b-a55b (work): Transient: InternalServerError: Error code: 503 - Service temporarily overloaded
- failed attempt: nvidia/nemotron-3-ultra-550b-a55b (work): Transient: InternalServerError: Error code: 503 - Service temporarily overloaded
