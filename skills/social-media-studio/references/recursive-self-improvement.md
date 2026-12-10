# Recursive Self-Improvement for Agent Systems

Status: ACTIVE_REFERENCE. This is a research and design reference, not a claim that this repository or any deployed agent already implements RSI.

## Operational definition

Recursive self-improvement (RSI) requires a system to modify the mechanism that produces future improvements and then use the modified mechanism in subsequent cycles. Improving a task answer, retaining a memory, rewriting a task Skill, or repeatedly running a fixed optimizer is not sufficient by itself.

## Editable agent components

- Prompt: direct conditioning and instructions.
- Memory: addressable records selectively recalled.
- Skill: reusable procedures selected and invoked.
- Harness: runtime support, context assembly, tool mediation, state, orchestration and verification.
- Improver/meta-procedure: how evidence is retrieved, failures diagnosed, changes abstracted/proposed, candidates evaluated/selected and updates consolidated.

These are functional roles, not mandatory separate agents or files.

## Five-level rubric

| Level | Meaning |
|---|---|
| L1 | Manual improvement |
| L2 | Assisted improvement |
| L3 | Programmatic improvement under a fixed improver |
| L4 | Bounded RSI: the improver itself changes and is reused |
| L5 | General RSI across broad, evolving domains |

A system's label or number of iterations does not determine its level. Identify the changed artifact, its subsequent invocation and measured effect.

## Seven analytical functions

Collect, Evaluate, Diagnose, Abstract, Update, Verify and Consolidate. They are revisitable responsibilities, not a fixed linear pipeline. Evaluate explains the original trajectory; Verify tests the candidate change.

## Two coupled loops

- Fast loop: improve the task agent/Skill/harness for a current task.
- Slow loop: improve the procedure that generates, judges and retains those changes.

A candidate meta-procedure must be used in later improvement cycles. A document describing a better improver is not evidence that the better improver ran.

## Evidence for a bounded RSI claim

- Exact meta-procedure version and diff.
- Subsequent invocation of that modified procedure.
- Frozen-vs-updated improver comparison from the same starting state.
- matched model, tools, verifier and candidate/compute/review budgets.
- The modified improver is invoked in at least two distinct subsequent improvement cycles, with receipts showing the changed procedure actually ran.
- Independent held-out tasks and deliberate counterexamples.
- Separate task quality, meta-productivity, transfer, regression and cost measures.
- Independent review, protected evaluator, rollback and provenance.
- No modification of owner goals, permissions or acceptance oracle by the improver.

Do not treat CI, model self-rating, a larger archive or one successful task as proof of RSI.

## Research sources

- The Path to Recursive Self-Improving Agents (2026): https://self-improving-agent.com/
- From Harness Optimization to Recursive Self-Improvement (working survey, 2026): https://lucasxinyu.github.io/harness-rsi/paper/
- When, Where, and How Experience Becomes Structure (2026 preprint): https://www.preprints.org/manuscript/202611.0261
- Darwin Gödel Machine: https://arxiv.org/abs/2505.22954
- Hyperagents: https://arxiv.org/abs/2603.19461
- RRSI: https://arxiv.org/abs/2609.24972
- Recuris: https://arxiv.org/abs/2608.24876
- MetaSkill-Evolve: https://arxiv.org/abs/2607.05297
- Skill∞: https://arxiv.org/abs/2610.35434

Several sources are recent preprints. Reported results are bounded experimental evidence, not proof of general RSI.


## 13. Operational application inside SMS

The RSI reference is not a decorative research note. Its operating route is:

- Normal owner task: current SMS Skill → self-learning.md §12 experience-to-action bridge → exact demand profile and relevant private Library evidence → method-to-action map → actual execution → outcome comparison.
- Material correction or repeated failure: the same task loop plus a root-cause decision about whether retrieval, application, method, executor or verifier failed.
- System/agent evolution request: invoke the existing learning_and_evolution capability, load this RSI reference and self-learning.md §13, freeze the current improver, make a scoped candidate change, and plan the next real improvement cycles.
- Private evidence remains in the existing Library. Public repository changes may contain generic methods, non-personal rules, source references and validation evidence, never raw private chats or owner-specific profile data.

A case is operationally useful only when its evidence is either reused to change/protect a current decision, or explicitly rejected as not applicable/contradictory. A method is useful only when its mechanism is bound to an action and a falsifiable acceptance check. A meta-improver change is useful only when the changed procedure is used again and improves later changes.

### Current application receipt — 2026-12-02

- Existing source records retrieved before further architecture decisions: CROSS_CHAT_METHOD_SYNTHESIS_2026-11-27.md, CROSS_CHAT_EXPERIENCE_CASEBOOK.md, PROCESS_QUALITY_BASELINE.md, SESSION_CASE_ARCHIVE_PROTOCOL.md, eight recent Session Case records, private cross-project index/taxonomy/backlog, and the current PR/checkpoint/source files.
- Reused: archive completeness boundary, Case 11's retrieval/application gap, existing RSI-01 phase plan, existing self-learning evidence ladder and current capability route.
- Protected decision: do not reanalyse archived video projects or create another project/memory database; improve the existing retrieval/application procedure and its meta-improver.
- Outcome: one assisted architecture-task application. This is not an independent natural media-task replay, not evidence of native fresh-chat Skill activation and not L4 RSI.
