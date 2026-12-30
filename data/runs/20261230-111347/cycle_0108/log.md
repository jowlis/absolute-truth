# Cycle 108: mission (productive)

- Planner: Nemotron (NVIDIA, nvidia/nemotron-3.5-super-vl-120b-a12b)
- Worker: Gemini (Google, gemini-3.8-flash)
- Reviewer: Nemotron (NVIDIA, nvidia/nemotron-3.5-super-vl-120b-a12b)
- Time: 2026-12-30T11:23:33+00:00 to 2026-12-30T11:36:39+00:00
- Rules: constitution v3, core fingerprint 935dd7bb3ef827a9
- Models that replied: gemini-3.6-flash, gemini-3.8-flash, nvidia/nemotron-3.5-super-vl-120b-a12b
- Usage: 11 API calls (3 failed attempts), 607139 input tokens, 18183 output tokens, $0.0000

**Task:** Catalogue and verify Bong et al. (2020) strong no-go theorem on the reality of the wavefunction: Verify via arxiv_search/wikipedia_search the exact citation, statement, and assumptions of Bong et al. (2020), "A strong no-go theorem on the reality of the wavefunction" (expected Nature Physics 16, 1199-1205; arXiv:1905.06232 - confirm, do not assume), and formulate 2-4 findings: (1) verifiable theorem statement/citation with unverified-by-tool flags for any element not confirmed (print volume/page/DOI); (2) conceptual formal definitions of assumptions (measurement independence/no-superdeterminism, Born rule applied to Wigner's friend measurements, absoluteness/single-world outcomes); (3) verifiable/conceptual domain-boundaries finding (drops PBR's preparation independence; relies on no-superdeterminism; extended Wigner's friend scenario; relation to PBR and Frauchiger-Renner; does not rule out psi-epistemic models violating measurement independence). Each finding: confidence, type, refutation_condition, sources, builds_on (F0304-F0309, F0310-F0312), unverified-by-tool flags.

**Why this allocation:** -

**What was done:** Verified via `arxiv_search` the paper Bong et al. (2020). Corrected the expected arXiv ID and title: arXiv:1905.06232 is an unrelated paper on control systems, while the actual paper is arXiv:1907.05607v4, titled 'A strong no-go theorem on the Wigner's friend paradox' by Kok-Wei Bong, Aníbal Utreras-Alarcón, Farzad Ghafari, Yeong-Cherng Liang, Nora Tischler, Eric G. Cavalcanti, Geoff J. Pryde, and Howard M. Wiseman (published in Nature Physics 16, 1199-1205 (2020)). Formulated three findings covering: (1) verifiable theorem statement and citation with unverified-by-tool flags for print volume/page/DOI; (2) conceptual operational definitions of the three Local Friendliness assumptions (Absoluteness of Observed Events, No-Superdeterminism/Measurement Independence, Locality) and Born rule applicability; (3) conceptual domain boundaries, comparison with PBR (dropping preparation independence) and Frauchiger-Renner (theory-independent Bell-type inequalities), and evasion routes (superdeterminism, non-locality, non-absolute outcomes).

**Results (new findings):**
- F0313 (supported): Bong et al. (2020) prove a strong no-go theorem on the Wigner's friend paradox (arXiv:1907.05607v4; published in Nature Physics 16, 1199–1205): in an Extended Wigner's Friend Scenario (EWFS), quantum predictions violate theory-independent Local Friendliness (LF) inequalities derived from three fundamental assumptions: (i) Absoluteness of Observed Events (AOE), (ii) Locality / Local Agency (L), and (iii) No-Superdeterminism / Measurement Independence (NS). Clarification: The prompt expected arXiv:1905.06232 and title 'A strong no-go theorem on the reality of the wavefunction', but tool search confirmed arXiv:1905.06232 is an unrelated control systems paper, while arXiv:1907.05607 is the actual Bong et al. preprint titled 'A strong no-go theorem on the Wigner's friend paradox'. Print volume (16), page range (1199–1205), and publisher DOI are flagged unverified-by-tool.
- F0314 (conceptual): Operational definitions of the three core Local Friendliness (LF) assumptions in Bong et al. (2020): (1) Absoluteness of Observed Events (AOE): every observation registered by an observer (including an inner observer / friend inside an isolated laboratory) has a single, unique, observer-independent value c ∈ O governed by a well-defined global joint outcome probability distribution; (2) No-Superdeterminism / Measurement Independence (NS): observer measurement choices (x, y) are statistically independent of any underlying system variables λ prior to measurement (P(x, y | λ) = P(x, y)); (3) Locality / Local Agency (L): the outcome probability distribution in one lab given local variables is independent of distant measurement choices and distant outcomes (P(A | x, y, B, λ) = P(A | x, λ)). Additionally, the theorem assumes Born rule applicability to measurements performed by outer super-observers (Wigners) on isolated friend laboratories.
- F0315 (conceptual): Domain boundaries, comparative analysis, and evasion routes for Bong et al. (2020): (1) Drop of Preparation Independence: Unlike the PBR theorem (F0306, F0307, F0308), which strictly relies on Preparation Independence (λ₁₂ = λ₁ λ₂), Bong et al. drops Preparation Independence entirely, applying directly to co-prepared entangled states; (2) Comparison with Frauchiger-Renner: While Frauchiger-Renner (F0310, F0311, F0312) derives an internal logical contradiction assuming universal quantum mechanics and modal agent consistency, Bong et al. derive theory-independent Bell-type inequalities (Local Friendliness inequalities) that can be tested experimentally without assuming quantum mechanics for the underlying state λ; (3) Evasion Routes: Bong et al. does not rule out ψ-epistemic or realist models that violate No-Superdeterminism (superdeterministic models), models that violate Locality (non-local pilot-wave / Bohmian mechanics), or models that reject Absoluteness of Observed Events (Many-Worlds, Relational Quantum Mechanics, QBism).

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
- Minor: Claim 2's conditional-independence formulas (P(x,y|lambda)=P(x,y); P(A|x,y,B,lambda)=P(A|x,lambda)) are the worker's standard operationalization of No-Superdeterminism and Locality; the exact notation was not tool-quoted from the paper. This is acceptable because the finding is typed conceptual, but it should be read as a restatement, not a verbatim extraction. Claim 1's Nature Physics volume/page are asserted but correctly flagged unverified-by-tool.

**Roadmap changes:**
- added task T87 under M8: Catalogue and verify Bong et al. (2020) strong no-go theorem on the reality of the wavefunction
- T87 proposed -> active: chosen by the planner: M8 remains active with Bong et al. and Leggett-Garg still uncovered. Bong et al. is citation-grounded, single-paper, and completable in one session with arxiv_search/wikipedia_search (the tools that have worked reliably). It advances the quantum-ontology no-go sequence without depending on any blocked or contested work.
- T87 active -> done: worker and reviewer agree the goal was met

**Appeal check:** No. The claims are straightforward and honestly flag where tool confirmation is missing (venue/DOI). Notably, the worker corrected the prompt's mistaken title/arXiv expectation ('reality of the wavefunction' / 1905.06232) rather than shaping the result to fit it, which is anti-appeal behavior.

**Next step:** Record the three findings as supported/conceptual per the verdicts. The task goal (verify citation, statement, and assumptions; produce 2-4 findings with confidence, type, refutation_condition, sources, builds_on, and unverified-by-tool flags) is met. The worker's suggested next step (Leggett-Garg inequalities) may be taken up in a new cycle.

**Problems:**
- failed attempt: gemini-3.8-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.8-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.6-flash (web_search): RateLimited: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more info
