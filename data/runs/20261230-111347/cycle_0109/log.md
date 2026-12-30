# Cycle 109: mission (productive)

- Planner: Gemini (Google, gemini-3.8-flash)
- Worker: Nemotron (NVIDIA, nvidia/nemotron-3.5-super-vl-120b-a12b)
- Reviewer: Gemini (Google, gemini-3.8-flash)
- Time: 2026-12-30T11:36:39+00:00 to 2026-12-30T11:49:48+00:00
- Rules: constitution v3, core fingerprint 935dd7bb3ef827a9
- Models that replied: gemini-3.8-flash, nvidia/nemotron-3.5-super-vl-120b-a12b
- Usage: 8 API calls (1 failed attempts), 485655 input tokens, 19803 output tokens, $0.0000

**Task:** Catalogue and verify the Leggett-Garg inequality: macrorealism assumptions, temporal Bell inequality, and quantum violation bounds: Formulate 2-4 verifiable and conceptual claims with precise mathematical statements, exact domain boundaries, refutation conditions, and citations for: (1) The Leggett-Garg (1985) theorem citation and inequality formulation for temporal correlations of a dichotomic observable Q(t) ∈ {-1, +1} (e.g. K_3 = C₁₂ + C₂₃ - C₁₃ ≤ 1); (2) Formal operational definitions of the three foundational macrorealism postulates (Macroscopic Realism per se, Non-Invasive Measurability, and Induction); (3) Analytical and Python-verified derivation of the maximal quantum violation of the Leggett-Garg inequality for a two-level system (temporal Tsirelson / Lüders bound K_3 = 3/2 = 1.5); (4) Domain boundaries, evasion mechanisms, the clumsiness loophole, and operational discrimination via ideal negative-result measurements and No-Signalling in Time (NSIT) conditions.

**Why this allocation:** -

**What was done:** Completed task T88 (Milestone 8, Leggett-Garg / macrorealism pillar). Step 1: retrieved Wikipedia and arXiv sources establishing the Leggett-Garg inequality, the two original macrorealism postulates (macrorealism per se and non-invasive measurability), and the later-added induction/arrow-of-time postulate; confirmed the citation Leggett & Garg 1985 Phys. Rev. Lett. 54, 857 'Quantum mechanics versus macroscopic realism: Is the flux there when nobody looks?' via multiple independent arXiv papers that quote it (exact print volume/page not directly returned by tools, flagged unverified-by-tool). Step 2: confirmed NSIT (no-signalling in time) condition P(Q(t2)) = sum_q1 P(q1,q2), the clumsiness loophole, ideal negative-result measurements, and that NSIT can be violated even when no Leggett-Garg inequality is violated (Kofler & Brukner arXiv:1207.3666; Halliwell arXiv:1704.01485; Uola et al. arXiv:1812.02346; Clemente & Kofler arXiv:1509.00348; Wilde & Mizel arXiv:1001.1777). Step 3: used run_python to implement the Lüders/projective-measurement two-time correlation for a precessing two-level system H = (hbar omega/2) sigma_z with Q = sigma_x, starting in |+x>. Numerically confirmed C(dt) = cos(omega dt) exactly at dt = 0, pi/6, pi/3, pi/2, 2pi/3, pi, and C(2 dt, no intermediate measurement) = cos(2 omega dt). At dt = pi/(3 omega): C12 = C23 = 1/2, C13 = -1/2, hence K3 = 1/2 + 1/2 - (-1/2) = 1.5 = 3/2, violating the macrorealist upper bound 1. Algebraically confirmed every single run gives K3 in {1, -3}, so any macrorealist average obeys -3 <= K3 <= 1. Compiled 4 findings (all within the 8-claim limit) with confidence, type, refutation conditions, sources, and builds_on dependencies; flagged bibliographic details not directly tool-verified as unverified-by-tool.

**Results (new findings):**
- F0316 (supported): Leggett-Garg theorem (Leggett & Garg, Phys. Rev. Lett. 54, 857, 1985, 'Quantum mechanics versus macroscopic realism: Is the flux there when nobody looks?'): for a dichotomic observable Q(t) in {-1,+1} measured at times t1,t2,t3, define the two-time correlation C_ij = <Q(t_i) Q(t_j)> (ensemble average over runs, with measurements assumed non-invasive). The three-term Leggett-Garg inequality for macrorealism is -3 <= K_3 = C_12 + C_23 - C_13 <= 1, equivalently the macrorealist upper bound K_3 <= 1 (and lower bound K_3 >= -3). Proof: for each individual run Q1,Q2,Q3 each in {-1,+1}, K3(run) = Q1 Q2 + Q2 Q3 - Q1 Q3 = Q2(Q1+Q3) - Q1 Q3 takes only the values +1 (if Q1 = -Q3, or Q1=Q3 with Q2 Q1 = +1) or -3 (if Q1=Q3 with Q2 Q1 = -1); averaging over runs keeps K3 in [-3,1]. n-time generalizations exist as families of multi-time correlation inequalities with corresponding macrorealist bounds. Citation details (authors, title, journal, year, PRL 54, 857) are confirmed by multiple independent arXiv sources quoting Leggett & Garg 1985; the exact print volume/page/DOI was not directly returned by the tools and is flagged unverified-by-tool.
- F0317 (conceptual): Operational definitions of the three macrorealism postulates: (MR) Macroscopic Realism per se: a macroscopic system with two or more macroscopically distinct states is at all times in one definite one of those states (the value of Q(t) exists independently of being measured). (NIM) Non-Invasive Measurability: it is possible in principle to determine which state the system is in without affecting the state itself or the subsequent system dynamics, so that measured two-time correlations equal the undisturbed correlations. (I) Induction / arrow of time: the statistical properties of an ensemble are determined by past preparations and past measurements; future measurement choices cannot influence earlier or present outcomes (no retrocausal influence). Note: Wikipedia's summary of Leggett & Garg 1985 lists two postulates (MR per se and NIM); the induction/arrow-of-time postulate is a standard third component in later macrorealism treatments and is stated here as a definitional position, not an empirical proposition. This is a conceptual finding (classification/definitions), so it can be good or bad but not true or false.
- F0318 (supported): Maximal quantum violation of the three-term Leggett-Garg inequality for a two-level system: for H = (hbar omega/2) sigma_z, dichotomic observable Q = sigma_x (eigenvalues +/-1), initial state |+x>, and sequential projective (Lüders) measurements at equal intervals Delta t, the two-time correlation is C(Delta t) = cos(omega Delta t), verified exactly by run_python at Delta t = 0, pi/6, pi/3, pi/2, 2pi/3, pi (omega=1) with zero numerical deviation. With C13 measured without an intermediate measurement at t2, C13 = cos(2 omega Delta t). At Delta t = pi/(3 omega): C12 = C23 = cos(pi/3) = 1/2 and C13 = cos(2pi/3) = -1/2, giving K_3 = C12 + C23 - C13 = 1/2 + 1/2 - (-1/2) = 3/2 = 1.5. This is the temporal Tsirelson / Lüders bound for the standard projective two-level Leggett-Garg test, violating the macrorealist bound K_3 <= 1 by 0.5 (the single-run algebraic range {-3, +1} still caps any macrorealist average at 1).
- F0319 (conceptual): Domain boundaries and operational discrimination: (a) Clumsiness loophole: a Leggett-Garg violation can be mimicked by invasive ('clumsy') measurements that disturb the dynamics, so a violation alone does not rule out macrorealism; it must be paired with an explicit non-invasiveness check (Wilde & Mizel arXiv:1001.1777; Huffman & Mizel arXiv:1609.05957; Halliwell arXiv:1901.03410). (b) Ideal negative-result measurements: a null detector click is taken to determine the state without physical interaction; quantum mechanically such a measurement still collapses the state and is typically invasive under experimental checks, so it does not by itself close the loophole unless invasiveness is independently verified. (c) No-Signalling in Time (NSIT): macrorealism requires the statistics at a later time to be independent of whether an earlier measurement was performed, P(Q(t2) = q) = sum_{q1} P(Q(t1)=q1, Q(t2)=q), for all one- and two-time probabilities; NSIT is a distinct necessary condition from the Leggett-Garg inequalities and can be violated by quantum theory even when no Leggett-Garg inequality is violated (Kofler & Brukner arXiv:1207.3666; Clemente & Kofler arXiv:1509.00348; Halliwell arXiv:1704.01485; Uola et al. arXiv:1812.02346). These define the operational boundary at which a temporal-correlation test genuinely discriminates macrorealism from quantum mechanics.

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
- added task T88 under M8: Catalogue and verify the Leggett-Garg inequality: macrorealism assumptions, temporal Bell inequality, and quantum violation bounds
- T88 proposed -> active: chosen by the planner: Milestone 8 has successfully catalogued the ontic status of the wavefunction (PBR theorem: T83-T85) and multi-observer measurement paradoxes (Frauchiger-Renner: T86; Bong et al.: T87). The Leggett-Garg inequality is the landmark theorem testing realism across time rather than space, interrogating whether macroscopic systems possess definite observer-independent values when unobserved. This directly advances M8 toward completing its catalogue of foundational limits on observer-independent reality.
- T88 active -> done: worker and reviewer agree the goal was met

**Appeal check:** None. The claims are mathematically precise, rigorously scoped with domain boundaries, and unverified bibliographic details were properly flagged.

**Next step:** Proceed to synthesize and close Milestone 8 (Quantum Foundations and Limits of Observer-Independent Reality), integrating the PBR, Frauchiger-Renner, Bong et al., and Leggett-Garg results into a comprehensive taxonomy of observer-independent realism.

**Problems:**
- failed attempt: gemini-3.8-flash (review): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
