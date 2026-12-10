# Self-Learning Protocol

> **Scope — task-neutral Social Media Studio:** Learning is continuous and evidence-triggered, not a fixed production stage or separate scheduler. CAOS remains the parent authority for decision quality and owner-level acceptance. The Studio records project-local candidates and locates shared knowledge; it never promotes candidates automatically. Current authority: repository-root `STUDIO_ENTRY.md` and `social_media_studio/data/studio_manifest.json`.

## 1. Trigger and classify before changing the system

Use this protocol when a quality gap, repeated failure, tool limitation, benchmark gap, source conflict or material ecosystem change appears.

Classify the cause before changing a global rule:

- **Local execution defect:** the project failed to apply an already-correct method. Repair the project; do not change global architecture.
- **Capability/tool gap:** the current method or tool cannot meet the required quality ceiling. Research alternatives and test the smallest material risk.
- **Quality-standard gap:** the team lacks an observable criterion, benchmark or evidence contract. Improve the standard.
- **Systemic architecture defect:** the workflow can repeatedly admit the same class of bad outcome. Only this category normally justifies a global runtime change.

Do not convert every failure into a new role, gate, prompt or permanent rule. Prefer replacing, simplifying or deleting weak mechanisms over stacking patches. A repeated material failure after an accepted fix is a reliability incident: preserve evidence and repair the enforcement/evaluation path before unrelated capability work.

## 2. Learning-source admission: default deny

Seeing content during a session does **not** make it a learning source. It does not become a durable learning source merely by appearing in the conversation. Ambient conversation, open tabs, unrelated chats, temporary research, user links, summaries, examples, transcripts and side tasks are outside the durable learning boundary by default. The declared work packet is the learning context boundary. Ambient conversation is context for the current response, not a durable source, unless explicitly admitted.

A source may enter a candidate only when it is:
1. internal project evidence produced by the declared workflow and present in the work packet;
2. explicitly imported as an external learning source with affirmative learning authorization and a durable source reference; or
3. a **scoped retrospective cross-chat source explicitly authorized by the owner**, retrieved through an available private context/Library source. The authorization must identify the relevant project/domain or chat subset; it never implies blanket account-wide ingestion.

The owner may explicitly ask SMS to learn from prior chats. That instruction is affirmative authorization for the named/relevant self-media history only. Retrieve only that scope, preserve date/source provenance, distinguish original transcript and artifact evidence from summary-level retrieval, and mark unavailable evidence UNKNOWN. Do not infer that every historical chat is in scope. Ambient conversation, unrelated chats, temporary research and unrelated user details remain excluded by default.

If material is marked do not learn, do not persist, exclude from the system, or equivalent, exclude it before durable serialization. Do not create a topic/title/URL/fingerprint denylist for excluded material; that would itself persist a trace. If provenance or authorization cannot be proved, reject the candidate rather than guessing. Never commit raw private conversation, user-specific preference profiles or private case histories to a public repository.

## 3. Candidate record

A candidate must preserve:

- the concrete problem and the original acceptance failure or measurable baseline;
- the proposed mechanism, not merely a tool/model name;
- the declared applicability and non-applicability boundaries;
- source references and exact supporting evidence, including whether the source is a transcript, artifact, structured runtime record or retrieved summary;
- the owner correction/selection and the amount/type of preventable rework where observable;
- counterexamples and explicit failure conditions;
- replay references and the task contexts in which they were tested;
- a rollback/fallback path;
- owner burden and cost before/after, or a reasoned N/A.

The project learning table is a candidate ledger. `record_learning` always creates `CANDIDATE`. It is not a global method registry and it does not grant execution authority.

Direct-session work may not have a Studio project. Materiality alone is not persistence authorization. Keep direct temporary episodes in current working memory; only an explicit owner archive instruction authorizes one unique current-session case, under the STUDIO_ENTRY archive contract. Do not auto-edit the casebook or any shared record. This is an episodic source, not a second task ledger. Keep private owner preferences in a separate private profile; do not mix them into the public method catalog.

An explicit owner preference is authoritative within its scope and may be applied immediately. It is not an empirical method claim and does not need two replays. A method proposed from observed success/failure remains a candidate until the complete evidence ladder is satisfied. Never promote a one-off selection or a personal taste into a universal craft rule.

### Consolidate by mechanism, not by case

Separate the episode's literal facts, owner preference, selected decision, general explanatory mechanism, executable procedure, observable quality oracle and negative evidence. Start with the existing catalog and exact demand profiles. If a mechanism already has an owner, amend or challenge that source, not a second overlapping skill. Create a new professional reference only for a demonstrated distinct responsibility with no suitable owner; link it to exact demand(s), explicit trigger, non-use condition, evidence level and rollback. Generalize by varying surface topic, medium, audience and conditions; keep invariants and expose counterexamples. Do not generalize a successful phrase, genre, model, parameter, or a single numerical threshold. Use the least complex method sufficient for the uncertainty: explanatory principle for judgment, procedure for repeatable decisions, code for stable deterministic operations. Keep private evidence in existing case records, generic method hypotheses in existing versioned sources, and pending transfer in the existing validation backlog. A scoped candidate may be made retrievable before promotion; mark its status and test it in real work. Reuse existing source authority and capability routes rather than inventing a new method registry, scheduler or mandatory fixed workflow. Record which decision changed, why, actual result and cost where observable; a retrieval or document edit is not evidence of effectiveness.

## 4. Evidence ladder for shared method promotion

A candidate becomes a shared `VERIFIED_OPERATION` only after the complete evidence chain is accepted:

1. **Real case:** demonstrate the method on an actual owner task with a measurable baseline or prior failure.
2. **Independent replay:** at least two replays on distinct task instances within the claimed applicability. A repeated run of the same unchanged fixture is not cross-task evidence.
3. **Counterexample:** at least one deliberate negative trial that exposes a boundary or failure condition. A valid counterexample does not mean the method should succeed outside its scope.
4. **Cross-task transfer:** demonstrate that the mechanism survives a different task context. Require cross-domain transfer whenever the method claims cross-domain applicability.
5. **Regression:** add a test that would detect recurrence of the original failure.
6. **Rollback:** preserve the previous accepted method and a clear fallback path.
7. **Owner burden/cost:** compare time, cost, credits, rework or coordination before and after; if not measurable, record why it is N/A.
8. **Independent readback:** the reviewer must not have produced the method, the tested outputs, the review report or the cited evidence.
9. **CAOS acceptance:** CAOS independently challenges the evidence, applicability, counterexamples, risk and owner outcome before shared promotion.
10. **Versioned change:** update the shared knowledge catalog and source method through a repository-versioned change containing the evidence, regression result and exact method revision.

No single success, Boolean self-assertion, opaque URI, provider marketing claim or model self-rating satisfies this ladder.

## 5. Owner preference, episode and method are separate knowledge types

- **Owner preference:** private, source-attributed, scoped, ranked and supersedable by current instruction. It guides choices but is not a claim that a method works universally.
- **Episode:** private, date- and task-scoped record of actual goal, source, corrections, failed approach, selected outcome, root cause and unresolved proof. Only explicitly archived direct sessions create a unique private Session Case; durable projects may retain project-local events and learning candidates within their exact scope.
- **Method:** reusable mechanism with explicit applicability, evidence, counterexamples, failure conditions, replay, rollback and lifecycle. It enters the shared catalog only through the full evidence gate.

A direct owner correction is not the same thing as a method validation. A summary-level prior-chat retrieval is useful for preference/episode synthesis but cannot be misreported as exact transcript evidence or independent replay.

## 6. Knowledge states and authority

- `ACTIVE_REFERENCE`: a source locator that may be consulted; it is not proof that the described method works.
- `VERIFIED_OPERATION`: a method independently validated within its exact recorded applicability and version.
- `CANDIDATE_REQUIRES_REVALIDATION`: an unvalidated proposal; not execution authority.
- `LEGACY_REFERENCE_ONLY`: historical material retained for context; not current authority.
- `RETIRED_EVIDENCE_ONLY`: preserved history without active authority.

Project candidates remain `CANDIDATE`. Shared knowledge promotion requires a versioned repository change with evidence, independent replay, regression and CAOS owner-level acceptance. There is no automatic promotion command. A method that is deliberately task-specific remains project-local rather than being generalized. Cross-project reuse must respect the declared applicability and be revalidated when the target context materially differs.

## 7. Sample-first is conditional on the deliverable

Before expensive or quality-critical production, test the smallest sample that can falsify the highest-risk assumption:

- writing: one representative hook, section or argument;
- static image: one key composition or hero frame;
- video/motion: a short representative motion sample, often 3–12 seconds when appropriate;
- research: one source-backed claim and its counterargument;
- platform packaging: one representative platform variant.

A sample must be judged against the intended final acceptance bar, not merely technical execution. Do not impose motion, audio or video prototypes on text-only or static-image work.

## 8. Research and method selection

When scouting is relevant, compare at least two plausible approaches using primary documentation, inspectable outputs, source code or credible failure reports. Evaluate quality ceiling, repeatability, cost, licensing, observability, coordination burden and lock-in. Distill each promising method into problem, mechanism, evidence, transfer boundary and a falsifiable prototype. Tool names alone never become architecture.

## 9. Governance and execution boundary

Learning is a continuous responsibility, not a mandatory LEARN stage or fixed role pipeline. Roles such as method author, reviewer and owner are temporary responsibilities assigned only when the demand requires them; they are not permanent workers. The task graph is derived from the current goal, and only declared dependencies block parallel work.

A local correction stays local unless evidence proves a systemic defect. Shared rules change only through the versioned knowledge path above. Rejected approaches remain recorded with why they failed so the system does not rediscover them as if new. Revalidate volatile provider facts before reuse, and never let a learned preference override a new owner instruction.


## 10. Archive-first retrieval and no redundant rework

Before reconstructing a previously completed owner task, retrieve the exact existing Session Case, relevant project record, historical audit and cross-project synthesis. Build a compact evidence-gap map: `PRESENT`, `ABSENT`, `CONTRADICTORY`, `STALE` or `UNAVAILABLE`. Reuse verified source facts, decisions, owner corrections, rejected methods, deliverables and QA. Re-open raw source material only when a specific missing/contradictory fact, changed requirement, new falsifier or actual output verification requires it. A derived project card does not replace its source Session Case; repeated inspection is not a new independent replay. Do not redo a task merely to demonstrate research.

Session archives preserve observable, decision-relevant evidence, not hidden chain-of-thought or necessarily a verbatim transcript. Keep this completeness boundary explicit; never invent missing evidence.

## 11. Recursive self-improvement: improve the improver, not only the task artifact

For system-evolution work, load `recursive-self-improvement.md`. Distinguish task-answer refinement, persistent experience, system/harness improvement and strict RSI. A task Skill rewrite under an unchanged Skill optimizer is not, by itself, RSI.

A strict RSI claim requires:
1. identify the exact improvement mechanism (retrieval, diagnosis, abstraction, proposal/search, review, selection, verification or consolidation);
2. modify that mechanism as a versioned candidate;
3. show the modified mechanism is actually invoked in subsequent improvement cycles;
4. compare old and new improvers from the same starting state, with matched model/tool/evaluator and candidate/compute budgets;
5. use independent held-out tasks not used to design/select the change, include counterexamples and report task utility, improvement productivity, transfer, regressions and cost separately;
6. preserve an evaluator, owner goal, permissions and rollback outside the improver's write scope;
7. obtain independent readback and CAOS acceptance before promotion.

Use the five-level rubric in the reference (L1 manual, L2 assisted, L3 fixed-procedure programmatic improvement, L4 bounded RSI, L5 general RSI) as a classification aid, not a certification by name. The seven functions Collect/Evaluate/Diagnose/Abstract/Update/Verify/Consolidate are revisitable analytical responsibilities, not a mandatory linear pipeline. Keep task-skill improvement and meta-procedure improvement as separate loops; a change to the former does not prove improvement to the latter.

Do not add a new controller, agent team, database or scheduler merely to represent these functions. Improve the smallest existing mechanism implicated by evidence. CI and model self-rating do not establish real owner-outcome improvement or RSI.


## 12. Experience-to-action bridge: a case must change or protect a real action

Use this contract on every substantive owner-facing task. It applies to direct conversational work and durable Studio work; it does not require a dummy project or a new ledger.

### Before the first consequential decision

1. Resolve the exact current owner demand and professional demand profile.
2. First bind the current conversation goal, deliverable and selected exact source identities per STUDIO_ENTRY. Retrieve only applicable generic methods and scoped stable preferences; the private routing index is a locator. A relevant authorized archived case may support a method choice, but never supply current task identity or state. Use the archive-first gap map only for explicit reconstruction of that exact archived task. Never retrieve an unrelated or unarchived temporary task as context.
3. Distinguish source authority and evidence level: current owner instruction, original owner message, verified file/tool record, derived summary, candidate method or unavailable evidence.
4. If a relevant source cannot be retrieved, mark the gap explicitly. Never imply that an uninspected archive or a summary-level source was read as an original.

### Convert retrieval into an action map

For each material source, record a compact mapping:

source@version → evidence/mechanism → current decision or action changed/protected → observable acceptance check → applicability boundary

Use one of these dispositions:

- APPLIED: the mechanism actually changes or protects a named current decision/action, with an observable check.
- CONSULTED_NO_CHANGE: the source was relevant and read, but the current evidence already supports the same decision; explain why no change was needed.
- NOT_APPLICABLE: the source's trigger or scope does not match this task.
- REJECTED: the source conflicts with stronger current evidence or its own counterexample/failure condition.
- UNRESOLVED: source version, applicability or evidence conflict remains material.

Reading, citing, remembering or listing a case is never sufficient to mark it APPLIED. Do not invent a change merely to prove reuse. A previously accepted project decision may be reused as a narrowly scoped decision lock; it is not thereby promoted into a general method.

### During execution

Use the map at the actual decision/effect boundary. Preserve valid prior decisions and completed verification. Reopen only the earliest dependency contradicted by a new owner instruction, changed input, stale source, unresolved evidence or a new falsifier. Do not repeat source analysis, prompt design, tool research or QA already supported by current evidence merely to demonstrate diligence. Keep CAOS challenge, authorization and independent acceptance in force.

### After execution

Compare the planned action map with the actual artifact, operation and outcome. Record one outcome per material mapping:

- APPLIED_EFFECTIVE: the mapped mechanism was used and the relevant acceptance check passed.
- APPLIED_INEFFECTIVE: the mechanism was used but failed its acceptance check.
- NOT_APPLIED_EXECUTION_LAPSE: a relevant method was retrieved but not used at the required decision.
- RETRIEVAL_MISS: relevant existing evidence was not found before the decision.
- NOT_APPLICABLE: the trigger/scope did not apply.
- OUTCOME_UNVERIFIED: execution occurred but no adequate independent outcome evidence exists.

Capture preventable owner corrections and avoidable rework separately from legitimate owner scope changes in the current session. Persist only within separately authorized exact archive, durable project or scoped learning change; never auto-update shared records. A successful artifact after repeated owner correction is not evidence that the learning loop worked.

### Repair the layer that actually failed

| Observed result | Correct improvement target |
|---|---|
| RETRIEVAL_MISS | Retrieval query, index, source locator, context assembly or freshness/invalidation |
| NOT_APPLIED_EXECUTION_LAPSE | Skill invocation, decision-to-action binding or execution enforcement |
| APPLIED_INEFFECTIVE | The professional method, its applicability or its acceptance criterion |
| Tool/operation failure | The actual executor, adapter or tool contract |
| Verifier/acceptance gap | The independent evaluation method or evidence contract |
| Stale/contradictory source | Version resolution and dependent-claim invalidation |

Do not respond to every failure by adding another memory, reminder, role or stage. If the right method was already available but not applied, improve application/retrieval enforcement; do not duplicate the method. If the method was applied and failed, challenge the method itself. Change the smallest responsible mechanism and preserve rollback.

A candidate method may be retrieved and tested within its declared scope before promotion, but must remain visibly a candidate. A real, distinct future task is the replay; rerunning the same fixture or rereading the same archive is not an independent replay.

## 13. Meta-improver operating contract

This is the operational bridge from ordinary experience learning to RSI. Trigger it on an explicit system-evolution request, a repeated material failure after a prior repair, or evidence that the learning procedure itself is causing preventable rework.

1. Freeze the baseline. Record the exact current self-learning, Skill/entry, routing and relevant harness revisions. Identify the actual improver path in use; do not compare against an imagined old process.
2. Evaluate the old loop. Use task evidence and action-map outcomes to locate the failing function: collection, retrieval, evaluation, diagnosis, abstraction, proposal, selection, application, verification or consolidation.
3. Challenge competing causes. Distinguish a missing method from a missed retrieval, an available-but-unapplied method, a bad method, a tool limitation, an inadequate verifier and a changed owner goal. Choose the cause using discriminating evidence.
4. Change the smallest meta-component. Make a versioned candidate change to the procedure that generates/retrieves/diagnoses/selects/applies/verifies future improvements. A task-Skill edit alone is not a meta-improver change.
5. Preserve an independent oracle. The improver cannot rewrite the owner's goal, permission boundary, verifier, held-out set or acceptance threshold used to judge itself.
6. Compare fairly. Where feasible, run frozen and updated improvers from the same starting evidence, with matched model/tools, candidate count, time/token/review budget and evaluator. Include a negative or contradictory case and held-out tasks not used to design/select the update.
7. Reuse the modified improver. Run at least two distinct subsequent improvement cycles with the updated procedure and preserve receipts proving it was invoked. Merely storing the updated document does not satisfy this step.
8. Measure separately. Report task quality, method-application success, retrieval precision/false positives, preventable owner corrections/rework, meta-productivity per fixed budget, transfer, regressions and cost. Do not trade off owner outcome quality for a higher number of edits or saved rules.
9. Retain or roll back. Require independent readback and CAOS acceptance. Keep rejected candidates and the prior accepted version. If an independent verifier is unavailable, retain a candidate and state the assurance limit; do not self-certify.

The current ChatGPT Library/Files path is a conversational bridge. The standalone Python runtime's knowledge_lookup reads the packaged repository catalog; it does not fetch private Library casebooks or prove native Skill selection. Do not claim a hard runtime gate or automatic fresh-chat activation from this operating contract. Verify those separately with first-party evidence.

A strict L4 claim remains unavailable until the modified improver is actually reused in later cycles and shows better meta-productivity on matched, held-out tasks. Until then, report ASSISTED_IMPROVEMENT or CANDIDATE_META_IMPROVEMENT.
