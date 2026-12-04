# Generation Governance

> **Scope — 2026-11-24:** Reusable admission, provenance, candidate and release principles. Apply only to relevant current effects; prior provider or stage-specific assumptions require revalidation. Current authority: `STUDIO_ENTRY.md` and the canonical Studio manifest.

Current architecture: `docs/standalone_social_media_studio.md`  
Provider benchmark method: `docs/provider_benchmark_protocol.md`

## Core boundary

Generation is not one gate. Treat these as separate governed events:

1. **candidate generation admission**;
2. **promotion to an accepted/current/canon project asset**;
3. **release admission**.

A safe candidate may exist without being approved. An unavailable release-grade reviewer must not automatically make all exploration impossible. Conversely, a file that looks good may never become accepted/canon/final merely because it exists.

The historical strict `generation_guard` remains available for legacy/high-assurance paths that intentionally require pre-generation isolated review. It is no longer the universal prerequisite for every bounded candidate experiment.

## No ungoverned side-channel promotion

Do not call an image/video/audio generator and then silently mount the output into durable accepted project state.

Any durable candidate generation must bind:

- exact project/context/shot identity;
- exact reference asset IDs/digests and intended roles;
- rights/consent evidence;
- current provider/capability evidence;
- mode/parameter/prompt/edit contract digest;
- truth mode;
- budget/retry/stop conditions;
- resulting artifact ref/digest and generation receipt.

A direct current-session tool call may be a valid executor when the session capability is real and the candidate admission is recorded. It does not become independent review or final authorization by virtue of being inside ChatGPT.

## Candidate generation admission

Before spending credits or creating durable media, require:

- clear narrative/explanatory job;
- must-have / must-not-have constraints;
- allowed generation/acquisition modes;
- reference bindings;
- current provider/tool capability and availability;
- commercial-use/rights/consent admission where applicable;
- product-truth compatibility;
- cash/credit/retry budget;
- graceful-degradation and stop conditions.

Exploration may use lower resolution, still/keyframe prototypes and cheaper sufficient engines. Candidate outputs remain `CANDIDATE` until explicitly promoted.

## Local programmatic graphics as a constrained route

`PROGRAMMATIC_GRAPHICS` is a deterministic local FFmpeg route for synthetic non-character information visuals (title/quote cards, metric cards and bar charts). It still requires a ShotContract that explicitly allows the mode, exact EditorialPlan/beat binding, truth/disclosure declaration, and source-claim IDs for factual data graphics. It emits a silent MP4 candidate, pixel-measured text-layout receipt and digest-bound technical QA receipt; text that cannot fit is rejected before rendering; an existing MediaGraph SHOT context plus digest-matching promoted reference versions can register it as CANDIDATE. It does not satisfy AI footage, real/product-truth evidence, IPOS identity, final audio, promotion or release. Never re-label this route as generative video.

## Shot/reference contract

For modern multimodal generation, a prompt is subordinate to the shot/reference contract. Capture as applicable:

- narrative job and world/beat state;
- duration/aspect/output target;
- image/video/audio reference roles;
- identity/continuity requirements;
- first/last-frame or keyframe requirements;
- camera/action/physics requirements;
- native audio/dialogue/SFX requirements;
- quality-vector floors;
- truth/risk class;
- budget and retry limit;
- stop conditions;
- exact provider request/prompt/edit digest.

Do not encode stable character/product/business truth only inside free-form prompt text.

## Source-bound visual mode preflight

For a static cover or other visual derived from source footage, an authorized source-frame/composite plan must route to actual frame extraction and controlled layout, not silently to generative recreation. A reference image passed to a generator is not a guarantee of pixel preservation. If the required source, framing, typography, pixel dimensions or executor cannot be reconciled, reopen the production-method decision; obtain a changed mode authorization only when it changes the brief. Inspect actual output lineage and visible content rather than trusting a planned frame or generation receipt. This is not a ban on explicitly requested expressive reconstruction or native image generation. For a frozen source-frame-only plan, call the existing `inspect-visual PLAN.json --source-frame-only` (or `inspect_visual_direction(plan, source_frame_only=True)` from the same source revision) immediately before the actual operation. Bind `frame_source_ref` to a digest-bound reference and `proposed_operation` to the selected executor: `FRAME_EXTRACT_OR_CROP` or `FRAME_COMPOSITE`; do not supply a synthetic operation label for a generation call. A mismatch reopens the plan. The check is read-only and optional outside that scoped requirement; it cannot intercept a bypassed native tool or prove pixel lineage. Recheck actual input/tool and compare output bytes and pixels afterward.

## Independent output variants and expressive overlays

For a multi-variant image demand, separate invariants (communication promise, selected copy, source role and factual boundary) from per-variant variables (frame, focal scale, subject relationship, hierarchy, safe area, orientation and typography). For a same-series aspect adaptation, bind the actual reference asset and role; protect the requested rendering language, identity, palette, typography style and motifs while adapting layout and scale. Verify accessible reference binding before generation and compare returned pixels against the baseline; if style or identity drifts, reopen reference, prompt, mode or provider diagnosis before retrying. An explicitly requested new visual direction is not a same-series adaptation. Compare reuse/crop, controlled layout and independent generation against the actual requested variants. A crop is valid if it preserves the visual job and the owner permits it; independent generation is not automatically better. If separate final files are required, bind each tool call/output to its own variant and reject a collage or an ambiguous artifact association; use separate calls when the tool cannot reliably return separately identified outputs. Check actual file count, dimensions and pixels individually; measure exact pixel constraints without silently relaxing to a near ratio. Inspect representative display-size previews. A small preview is diagnostic, not target-audience acceptance. For expressive reconstruction, distinguish invented icons, labels, interfaces or visual metaphors from factual source elements; if they plausibly imply a false provenance or capability, revise or disclose rather than treating an evocative design as source evidence.

If unwanted old visual content reappears, first discriminate inherited approved references, accidental attachment, repeated brief/latent composition, tool output mismatch, and inaccessible provider context. Remove only unauthorized influences from the next request, vary the causal control and inspect the actual output. Deleting an archived file is not proof of clearing the model's context; do not delete material to test a theory without scope and evidence. Reference analogy: MDN Responsive images, https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images (art direction vs resolution switching); its browser example illustrates separate composition from resolution, not a social-media quality guarantee.

## Controlled visual revisions and feature-level continuity

When an existing visual character, style or layout is intended to remain recognizable, compare source images at a representative scale. Separate identity features (proportions, shape relationships, salient attributes), style (line, form, lighting, material, palette, texture and rendering grammar), content, composition, typography and format. Choose the intended fidelity level (source frame, controlled edit, expressive recreation, new design); the source and current owner instruction determine which attributes are invariant. A change of style need not change copy; a change of aspect need not change identity. Compare authorized deltas with actual returned attributes. Reuse existing references and current tools, and use controlled text layout if exact text/font/placement is required and an appropriate executor is available. Native generation may produce an illustration candidate, but cannot prove precise typography or source-pixel fidelity by prompt alone. Review small previews for readability and large previews for identity and artifacts; do not infer aesthetic or user acceptance from either. Distinct variants may share an approved composition where appropriate; do not infer distinct creative decisions from different file digests.

If outputs repeatedly drift, compare actual edit/compose/reframe with generation rather than repeating a generic prompt. A wholly new illustration or a deliberately different character is a counterexample to preservation; no universal source similarity threshold. Keep original and last valid version as rollback; record planned versus actual operation, not merely a successful receipt.

## Provider evidence semantics

Provider/model capabilities, price, availability, terms and deprecation state are volatile observations. Official documentation can establish current supported controls/limits/terms; it does not establish our production quality score.

Production quality routing uses owner benchmark or exact production evidence bound to outputs. Provider-issued request/run IDs, local context/trace IDs, raw request/response digests and proof refs remain separate evidence classes.

## Promotion gate

Generated output is evidence, not success.

Promotion evaluates the exact take against the shot-specific quality vector and risk:

- identity/subject continuity;
- world/background consistency;
- temporal stability/flicker;
- motion/physics;
- shot/prompt adherence;
- camera execution;
- visual craft;
- audio sync/craft where relevant;
- editability/extension quality;
- truth/product fidelity;
- rights/provenance;
- platform/brand/IP constraints.

HIGH/HERO/BRAND_TRUTH assets require proportionate independent evidence when the policy says so. If `ATTESTED_ISOLATED` review is required but no trusted executor is actually available, promotion is blocked; the candidate may remain historical/exploration evidence.

Low-risk candidates may promote under a lighter declared evidence tier when their exact policy permits it.

## Legacy strict pre-generation challenge

Some historical projects or explicit high-assurance work may still invoke `generation_guard.py`.

When that path is selected, Art Director, Creative Director and Red Team review evidence must be resolved outside the brief and bound to its exact digest. Inline `PASS` text is never proof. Required execution/run/context/trace identities must remain distinct as configured.

Do not weaken that legacy path merely because the new architecture also supports a lighter candidate-only exploration path. These are different assurance contracts.

## Product-truth rule

For exact factual product appearance, UI, material, configuration or demonstrated behavior, synthetic media cannot serve as observed evidence. Use verified real/authorized product assets at truth-critical points or frame generated material explicitly as explanatory/hypothetical visualization.

Real-person likeness/voice references require consent/authorization evidence.

## Edit/modify/extend before regenerate

When a take is close and the current tool supports controlled modify/edit/extend/retime/local repair, compare expected acceptance cost with full regeneration. Preserve untargeted performance/camera/content when possible.

Every edit creates a derived asset/version with lineage; it never destructively overwrites the accepted original.

## Post-generation learning

A failed take must feed a typed failure taxonomy and, when material, a learning candidate. Do not keep rewriting prompts blindly while repeating the same mechanism.

Track:
- provider/model/mode;
- benchmark/shot archetype;
- cost/latency;
- retry/rejection reason;
- quality-vector failure;
- whether a different control/edit/degradation route solved it.

A useful provider-specific lesson is volatile and may expire. A durable production rule needs scope/generalization analysis, counterexamples and regression/replay evidence.

## Dedicated improvement cell

Production Methodologist scouts mechanisms and benchmarkable alternatives. Red Team searches for counterexamples/self-deception. Evolution Engineer proposes the smallest durable rule/test/config change and identifies what it supersedes. Owner promotion remains separate.

The improvement cell may recommend a provider benchmark or architectural repair, but it may not convert vendor marketing copy, one good generation or one viral episode directly into production doctrine.
