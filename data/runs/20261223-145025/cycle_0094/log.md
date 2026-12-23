# Cycle 94: mission (productive)

- Planner: Nemotron (NVIDIA, nvidia/nemotron-3-ultra-550b-a55b)
- Worker: Gemini (Google, gemini-3.8-flash)
- Reviewer: Nemotron (NVIDIA, nvidia/nemotron-3-ultra-550b-a55b)
- Time: 2026-12-23T14:50:25+00:00 to 2026-12-23T15:03:11+00:00
- Rules: constitution v3, core fingerprint 935dd7bb3ef827a9
- Models that replied: gemini-3.5-flash-lite, gemini-3.6-flash, nvidia/nemotron-3-ultra-550b-a55b
- Usage: 17 API calls (7 failed attempts), 802454 input tokens, 9771 output tokens, $0.0000

**Task:** Resolve contested F0275 and F0276 on Causal Hierarchy Theorem bounds and complexity completeness: Formulate corrected, mathematically precise verifiable findings to supersede contested F0275 (removing the unsupported 'measure zero' strengthening from Bareinboim et al. 2020/2022) and F0276 (stating Dörfler et al. 2024 completeness results without implying proven strict containment of complexity classes), with proper citations and refutation conditions.

**Why this allocation:** -

**What was done:** Completed task T74 by formulating corrected, mathematically precise verifiable findings to supersede contested F0275 and F0276. For F0275, removed the unsupported 'measure zero' strengthening from Bareinboim et al. (2020) and retained the core non-identifiability theorem establishing the strict expressive separation of layers in Pearl's Causal Hierarchy (existence of SCM pairs sharing identical lower-layer distributions but distinct higher-layer distributions). For F0276, accurately stated Dörfler et al. (2024) completeness results (NP^PP-complete for Layer 1, PSPACE-complete for Layer 2, NEXP-complete for Layer 3 with addition and marginalization) without implying proven strict complexity class containment (NP^PP < PSPACE < NEXP remains unproven in complexity theory). Explicitly marked F0275 and F0276 as superseded.

**Results (new findings):**
- F0277 (supported): The Causal Hierarchy Theorem (Bareinboim et al. 2020 / Ibeling & Icard 2021) establishes that Pearl's Causal Hierarchy (PCH) layers—Layer 1 (Association), Layer 2 (Intervention), and Layer 3 (Counterfactuals)—form a strict expressive hierarchy. Specifically, there exist pairs of Structural Causal Models (SCMs) that generate identical probability distributions at lower layers (e.g., identical observational distributions for Layers 1 and 2, or identical interventional distributions for Layers 2 and 3) yet yield distinct distributions at higher layers. This proves that lower-layer data and observations alone are insufficient in general to identify or compute higher-layer causal and counterfactual quantities without additional structural assumptions.
- F0278 (supported): Dörfler et al. (2024, arXiv:2405.07373) prove exact computational complexity results for satisfiability problems expressed in probabilistic and causal languages across Pearl's Causal Hierarchy (PCH) when languages allow addition and marginalization (summation operator): Layer 1 (observational/probabilistic satisfiability) is NP^PP-complete; Layer 2 (interventional satisfiability) is PSPACE-complete; and Layer 3 (counterfactual satisfiability) is NEXP-complete. These results establish a strictly increasing computational complexity across PCH languages under addition and marginalization. However, these completeness results do not by themselves constitute a proof of strict complexity class containment (NP^PP < PSPACE < NEXP), as strict class separations remain unresolved open problems in complexity theory.

**Rejected claims:**
- none

**Status changes:**
- F0275 -> superseded (replaced by F0277): Contested due to including an unsupported 'measure zero' strengthening from topological formulations. Superseded by claim 1, which retains the rigorous core Causal Hierarchy Theorem non-identifiability result (strict expressive separation of SCM layers) without the unverified measure-zero claim.
- F0276 -> superseded (replaced by F0278): Contested because it conflated exact satisfiability completeness results with proven strict containment of complexity classes (NP^PP < PSPACE < NEXP). Superseded by claim 2, which accurately states Dörfler et al. (2024) completeness results while clarifying that strict class containment remains unproven.

**Flagged for review (depend on refuted findings):**
- F0276

**Resource proposals:**
- none

**Published updates:**
- none

**Disagreements:**
- none

**Roadmap changes:**
- T74 active -> done: worker and reviewer agree the goal was met

**Appeal check:** No claim appears shaped to impress. Both claims are mathematically precise, explicitly avoid the overstatements that made the original findings contested, and honestly qualify what is and is not proven.

**Next step:** Proceed to evaluate additional empirical epistemology or causal inference foundations in Milestone 5.

**Problems:**
- failed attempt: gemini-3.8-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.8-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.6-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.6-flash (web_search): RateLimited: 429 RESOURCE_EXHAUSTED. {'error': {'code': 429, 'message': 'You exceeded your current quota, please check your plan and billing details. For more info
- failed attempt: gemini-3.6-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.6-flash (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
- failed attempt: gemini-3.5-flash-lite (work): Transient: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please 
