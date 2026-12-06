# Cycle 46: mission (productive)

- Planner: Nemotron (NVIDIA, nvidia/nemotron-3-ultra-550b-a55b)
- Worker: Gemini (Google, gemini-3.8-flash)
- Reviewer: Nemotron (NVIDIA, nvidia/nemotron-3-ultra-550b-a55b)
- Time: 2026-12-06T12:34:55+00:00 to 2026-12-06T13:04:19+00:00
- Rules: constitution v3, core fingerprint 935dd7bb3ef827a9
- Models that replied: gemini-3.8-flash, nvidia/nemotron-3-ultra-550b-a55b
- Usage: 17 API calls (2 failed attempts), 372678 input tokens, 19733 output tokens, $0.0000

**Task:** Catalogue and verify Quantum Thermodynamic Uncertainty Relations for non-equilibrium steady states: Formulate verifiable claims with precise mathematical statements, exact domain boundaries, refutation conditions, and citations for: (1) Quantum TUR for non-equilibrium steady states (Ptaszynski 2019, Guarnieri et al. 2019); (2) Domain assumptions (Lindblad dynamics, detailed balance, steady-state conditions).

**Why this allocation:** -

**What was done:** Executed task T30: Catalogued and verified Quantum Thermodynamic Uncertainty Relations (QTURs) for non-equilibrium steady states (NESS). Evaluated the seminal literature: (1) Ptaszynski (2018, 2019) and Agarwalla & Segal (2018) establishing coherence-induced violations of the classical bound Q < 2 in quantum transport; (2) Carollo et al. (2019) deriving large-deviation bounds for Lindbladian open systems and identifying conditions under which quantum detailed balance preserves or violates the classical TUR; (3) Guarnieri et al. (2019) establishing the geometric QTUR for McLennan-Zubarev steady states via the Quantum Cramér-Rao bound; and (4) Timpanaro, Guarnieri, Goold, & Landi (2019) deriving universal saturable TUR bounds from exchange fluctuation theorems applicable to quantum systems.

**Results (new findings):**
- F0148 (supported): Coherence-Induced Violation of the Classical TUR in Quantum NESS: In quantum non-equilibrium steady states (NESS) with quantum coherence, the classical Thermodynamic Uncertainty Relation (TUR) bound Q = Var(J_τ) σ τ / ⟨J_τ⟩² ≥ 2 can be violated, allowing Q < 2. In open quantum systems governed by coherent tunneling or non-commuting Hamiltonian driving (e.g., multi-level quantum dots or coherent thermoelectric transport), unitary inter-level tunneling suppresses stochastic Poissonian noise relative to dissipative jump transitions, proving that quantum coherence acts as a thermodynamic resource enabling enhanced current constancy (lower relative variance) at fixed entropy production rate σ.
- F0149 (supported): TUR in Lindbladian Open Systems: Detailed Balance vs. Coherent Breakdown: For open quantum systems governed by a time-independent Lindblad master equation dρ/dt = -i[H, ρ] + ∑_k (L_k ρ L_k^† - (1/2){L_k^† L_k, ρ}) in a unique non-equilibrium steady state L(ρ_ss) = 0, the classical TUR Q ≥ 2 is preserved for jump counting currents if the Lindbladian satisfies quantum detailed balance (KMS detailed balance) and the steady state commutes with the system Hamiltonian ([ρ_ss, H] = 0, suppressing stationary coherences between distinct energy eigenstates). When the generator contains non-commuting jump operators or non-vanishing stationary coherences in the energy eigenbasis, tilted Liouvillian large-deviation analysis reveals that the classical quadratic rate-function bound fails, leading to violations of Q ≥ 2.
- F0150 (supported): Geometric Quantum TUR for Non-Equilibrium Steady States via Quantum Cramér-Rao Bound: For a quantum system in a non-equilibrium steady state described by the McLennan-Zubarev ensemble ρ_ss ∝ exp(-β(H - ∑_k A_k Q_k)) driven by thermodynamic affinities A = (A_1, A_2, ...), the relative precision of any time-integrated steady-state current J_τ = ΔQ_τ / τ satisfies the universal geometric quantum thermodynamic uncertainty relation Var(J_τ) / ⟨J_τ⟩² ≥ 1 / (τ F_Q(A)), where F_Q(A) is the Quantum Fisher Information of ρ_ss with respect to the affinity parameter A. Because F_Q is bounded by the quantum relative entropy and state geometry, this establishes a fundamental quantum Cramér-Rao precision limit that incorporates quantum coherences and reduces to the classical bound in the commuting, high-temperature limit.
- F0151 (supported): Universal Fluctuation-Theorem TUR for Quantum and Classical Systems: For any classical or quantum system satisfying an exchange fluctuation theorem for thermodynamic currents across multiple reservoirs (P_τ(ΔX) / P_τ(-ΔX) = exp(∑_i A_i ΔX_i) = exp(σ_τ)), the precision of any time-reversal-antisymmetric current J satisfies the universal lower bound Var(J) / ⟨J⟩² ≥ f(⟨σ⟩), where f(σ) = csch²(g(σ/2)) and g(x) is the inverse function of x tanh(x). In the near-equilibrium limit (⟨σ⟩ → 0), f(⟨σ⟩) = 2/⟨σ⟩, matching the classical TUR; for arbitrary far-from-equilibrium regimes, f(⟨σ⟩) provides a tighter, saturable bound that holds universally for arbitrary quantum, non-Markovian, or strongly coupled systems obeying exchange fluctuation theorems.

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
- T30 active -> done: worker and reviewer agree the goal was met

**Appeal check:** No claim appears shaped to impress. All are technical, precise statements with explicit domain boundaries, refutation conditions, and honest confidence levels. The worker correctly identifies where quantum effects violate or modify classical bounds without overstating universality.

**Next step:** Proceed to task T31 (finite-time dynamic quantum TURs for time-dependent protocols and transient states) as suggested, or any other priority task from the mission plan.

**Problems:**
- failed attempt: gemini-3.8-flash (web_search): RateLimited: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more info
- failed attempt: gemini-3.8-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
