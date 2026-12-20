# DormFix — SECT-4231 Project Management Workspace

Web-based maintenance system for dormitories developed under a hybrid delivery approach (predictive gates with two 2-week Scrum sprints during Weeks 5–8).

## Repository Contents
- `README.md` — Project overview, team roles, baseline dates, and governance rules.
- `schedule/dormfix_schedule.csv` — Frozen 17-activity schedule baseline (`A`–`Q`) with WBS codes, predecessors, float, owners, and critical-path flags.
- `scripts/pert_cpm.py` — Helper script for verifying PERT expected durations and the 58-day critical path.

## Team Structure (M1–M5)
- **M1 (Tsion):** Project Manager, Scrum Master — Integration | Ch 1, 2, 11; App A, B
- **M2 (Fayka):** Business Analyst, Product Owner — Frontend | Ch 3, 7; App C, D, K
- **M3 (Leul):** Scheduler, Tools Lead — Backend | Ch 4, 8; App E, F, N
- **M4 (Ayantu):** Cost and Performance Lead, Compiler — Database and notifications | Ch 5, 9, 10; App G, L, M; abstract, formatting
- **M5 (Biruk):** Quality and Risk Lead — Testing | Ch 6; App H, I, J; paper review

## Key Dates & Baseline
- **Drafting deadline:** December 22, 2026
- **Compilation & proofreading:** December 23, 2026
- **Final submission:** December 24, 2026 (`SECT4231_GroupName_DormFix_Final.pdf`)
- **Schedule baseline:** January 4, 2027 – March 26, 2027 (58-day critical path, 2-day schedule reserve)
- **Acceptance thresholds:** ≥ 95% test cases passed, 0 open critical defects before acceptance, ≥ 80% UAT acceptability

## Governance & Terminology
- Fixed domain terms: `DormFix`, `resident`, `proctor`, `technician`.
- Baseline/scope changes require M1 announcement to the whole group; survey placeholders (`[SURVEY: ...]`) are resolved at compile time by M1, and cross-references (`[Table: ...]`, `[Figure: ...]`) are compiled by M4.
- Only real workspace artefacts and tool actions are documented in Appendix N.
