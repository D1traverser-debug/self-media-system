from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
POLICY = ROOT / "skills/social-media-studio/references/self-learning.md"


def test_ad_hoc_session_material_is_not_implicitly_a_learning_source():
    text = POLICY.read_text(encoding="utf-8")
    assert "Seeing content during a session does **not** make it a learning source." in text
    assert "outside the durable learning boundary by default" in text
    assert "The declared work packet is the learning context boundary." in text
    assert "Ambient conversation" in text


def test_external_learning_requires_explicit_import_and_authorization():
    text = POLICY.read_text(encoding="utf-8")
    assert "explicitly imported as an external learning source" in text
    assert "affirmative learning authorization" in text
    assert "If provenance or authorization cannot be proved, reject the candidate" in text


def test_no_learn_exclusion_must_not_be_implemented_as_a_content_denylist():
    text = POLICY.read_text(encoding="utf-8")
    assert "exclude it before durable serialization" in text
    assert "Do not create a topic/title/URL/fingerprint denylist" in text
    assert "that would itself persist a trace" in text



def test_explicit_owner_authorized_cross_chat_import_is_a_scoped_exception():
    text = POLICY.read_text(encoding="utf-8")
    assert "scoped retrospective cross-chat source explicitly authorized by the owner" in text
    assert "relevant self-media history only" in text
    assert "Ambient conversation, unrelated chats" in text
    assert "summary-level retrieval" in text
    assert "Never commit raw private conversation" in text


def test_direct_session_learning_uses_private_episode_source_without_dummy_project():
    text = POLICY.read_text(encoding="utf-8")
    assert "Direct-session work may not have a Studio project." in text
    assert "private Library experience casebook" in text
    assert "rather than creating a dummy project" in text


def test_direct_session_learning_is_read_before_decision_and_write_after_material_event():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    assert "Direct-session continuity transaction — required for substantive owner-facing work:" in skill_text
    for token in (
        "Read before deciding.",
        "Bind retrieval to current action",
        "Compare after execution",
        "Persist material evidence",
        "PROCESS_QUALITY_BASELINE.md",
        "PERSISTED_READBACK_VERIFIED",
        "NOT_PERSISTED",
        "not a native runtime hook",
        "Native Skill selection and automatic execution in a fresh ChatGPT chat remain unverified",
    ):
        assert token in skill_text


def test_owner_preference_is_not_subject_to_method_promotion_threshold():
    text = POLICY.read_text(encoding="utf-8")
    assert "An explicit owner preference is authoritative within its scope" in text
    assert "does not need two replays" in text
    assert "A direct owner correction is not the same thing as a method validation." in text


def test_private_owner_profile_and_casebook_are_discovered_from_skill_entry():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    entry_text = (ROOT / "STUDIO_ENTRY.md").read_text(encoding="utf-8")
    for token in ("OWNER_PREFERENCE_PROFILE.md", "CROSS_CHAT_EXPERIENCE_CASEBOOK.md",
                  "PROCESS_QUALITY_BASELINE.md"):
        assert token in skill_text
        assert token in entry_text
    assert "current owner instructions" in skill_text.lower()
    assert "do not import unrelated conversations" in skill_text.lower()


def test_process_quality_separates_owner_scope_changes_from_preventable_assistant_failures():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    assert "PROCESS_QUALITY_BASELINE.md" in skill_text
    assert "Do not turn every rejected draft into a global rule." in skill_text


def test_candidate_methods_are_loaded_for_scoped_use_not_silently_skipped():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    assert "Candidate status is not a reason to skip a relevant professional reference." in skill_text
    assert "sms-studio knowledge --id ID --include-nonactive" in skill_text
    assert "bounded method hypothesis" in skill_text
    assert "Preserve its candidate status" in skill_text
    for demand in ("short_form_copy", "platform_title", "cover_copy", "cover_design", "long_form_editorial"):
        assert "`" + demand + "`" in skill_text


def test_exact_demand_profiles_point_to_the_expected_editorial_and_packaging_sources():
    import json
    profile = json.loads((ROOT / "social_media_studio/legacy/data/capabilities.json").read_text(encoding="utf-8"))
    groups = {g["id"]: g for g in profile["professional_capability_groups"]}
    assert "short-form-social-copy" in groups["editorial_writing"]["demand_profiles"]["short_form_copy"]["knowledge_refs"]
    assert "platform-packaging" in groups["platform_packaging"]["demand_profiles"]["platform_title"]["knowledge_refs"]
    assert "platform-packaging" in groups["platform_packaging"]["demand_profiles"]["cover_copy"]["knowledge_refs"]
    assert "visual-development" in groups["visual_design"]["knowledge_refs"]
    assert "platform-packaging" in groups["visual_design"]["demand_profiles"]["cover_design"]["knowledge_refs"]
    assert "visual-development" in groups["visual_design"]["demand_profiles"]["cover_design"]["knowledge_refs"]
    assert "DESIGN_RESEARCH_METHOD_V2" not in groups["visual_design"]["demand_profiles"]["cover_design"]["knowledge_refs"]
    assert "short-form-social-copy" in groups["platform_packaging"]["demand_profiles"]["platform_title"]["knowledge_refs"]
    assert "platform-packaging" in groups["platform_packaging"]["demand_profiles"]["platform_description"]["knowledge_refs"]
    assert {"generation-governance", "quality-gates"} <= set(groups["visual_design"]["demand_profiles"]["image_aspect_adaptation"]["knowledge_refs"])
    assert "quality-gates" in groups["verification_delivery"]["demand_profiles"]["visual_quality_review"]["knowledge_refs"]


def test_caos_parent_source_is_resolved_before_substantive_sms_decisions():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    entry_text = (ROOT / "STUDIO_ENTRY.md").read_text(encoding="utf-8")
    canonical = "D1traverser-debug/cognition-agent-os/.agents/skills/goal-grounded-semantic-review/SKILL.md"
    for text in (skill_text, entry_text):
        assert canonical in text
        assert "CAOS_SOURCE_READ_FOR_SESSION" in text
        assert "NATIVE_SKILL_SELECTION_VERIFIED" in text
        assert "native Skill selection" in text


def test_private_project_method_cards_are_retrieved_before_method_selection():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    entry_text = (ROOT / "STUDIO_ENTRY.md").read_text(encoding="utf-8")
    for text in (skill_text, entry_text):
        assert "/Social Media Studio/Methods/Cross-Project/INDEX.md" in text
        assert "/Social Media Studio/Methods/Projects/" in text
        assert "one-off owner-selected line" in text or "one-off selected phrase" in text
        assert "project decision" in text.lower()
        assert "counterexample" in text.lower()
    assert "do not bulk-load every card" in skill_text
    assert "matching keywords alone do not establish applicability" in skill_text


def test_short_continuation_phrases_trigger_cold_start_recovery():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    entry_text = (ROOT / "STUDIO_ENTRY.md").read_text(encoding="utf-8")
    for text in (skill_text, entry_text):
        for phrase in ("继续SMS", "继续推特长文1", "继续视频制作3"):
            assert phrase in text
        assert "Continuation Receipt" in text
        assert "do not ask the owner to restate" in text.lower() or "Do not ask the owner to repeat" in text
        assert "numeric suffix" in text.lower()
        assert "one narrow disambiguation" in text.lower()
        assert "retired" in text.lower()


def test_short_continuation_does_not_confuse_method_card_number_with_task_identity():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    entry_text = (ROOT / "STUDIO_ENTRY.md").read_text(encoding="utf-8")
    for text in (skill_text, entry_text):
        assert "project-card ID" in text
        assert "owner-confirmed mapping" in text or "owner-authored history" in text
        assert "method cards as learning locators, not active task state" in text or "summaries and method cards are locators only" in text


def test_continuation_receipt_keeps_decision_production_verification_and_outcome_separate():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    for token in ("production state", "verification state", "publication/performance state",
                  "selected", "implicitly locked", "rejected", "superseded",
                  "exact source/artifact version", "authorization limits"):
        assert token in skill_text


def test_self_learning_protocol_has_unique_ordered_sections():
    import re
    text = POLICY.read_text(encoding="utf-8")
    numbers = [int(x) for x in re.findall(r"^## (\d+)\.", text, flags=re.MULTILINE)]
    assert numbers == list(range(1, len(numbers) + 1))


def test_full_caos_execution_contract_is_not_optional_on_direct_tasks():
    # Structural source regression only; not a native cognition or quality test.
    for path in ("STUDIO_ENTRY.md", "skills/social-media-studio/SKILL.md"):
        source = (ROOT / path).read_text(encoding="utf-8")
        start = source.index("**Full CAOS execution — mandatory, not an optional depth setting.**")
        contract = source[start:source.index("\n\n", start)]
        for token in ("every in-scope decision and execution step", "both Direct Session and durable work",
                      "recursive questioning", "competing causes", "rechallenge", "before action",
                      "read back the actual result", "independently verify", "earliest contradicted decision",
                      "not workflow obligations", "not a fixed professional pipeline", "do not prove native selection"):
            assert token in contract
        assert "not the complete parent intake" in source
        assert "semantic-review file alone" in source


def test_generic_audiovisual_method_candidates_are_discoverable_by_exact_demand():
    import json
    catalog = json.loads((ROOT / "social_media_studio/data/knowledge_catalog.json").read_text(encoding="utf-8"))
    entries = {e["id"]: e for e in catalog["entries"]}
    profiles = json.loads((ROOT / "social_media_studio/legacy/data/capabilities.json").read_text(encoding="utf-8"))
    groups = {g["id"]: g for g in profiles["professional_capability_groups"]}
    routes = {"audiovisual-source-understanding": ("understanding_research", ["source_media_understanding", "source_audio_transcription"]), "audio-source-integrity": ("media_transform", ["original_audio_preservation", "audio_restoration", "audio_enhancement", "video_trim"])}
    for method, (group, demands) in routes.items():
        assert entries[method]["status"] == "CANDIDATE_REQUIRES_REVALIDATION"
        assert (ROOT / entries[method]["ref"]).is_file()
        for demand in demands:
            assert method in groups[group]["demand_profiles"][demand]["knowledge_refs"]
    assert "audio-source-integrity" not in groups["visual_design"]["demand_profiles"]["cover_design"]["knowledge_refs"]
    assert "audiovisual-source-understanding" not in groups["editorial_writing"]["demand_profiles"]["long_form_editorial"]["knowledge_refs"]
    for path in ("STUDIO_ENTRY.md", "skills/social-media-studio/SKILL.md"):
        assert "Method-first retrieval and consolidation" in (ROOT / path).read_text(encoding="utf-8")


def test_timed_text_and_revision_references_are_reachable_without_topic_specialists():
    import json
    catalog = json.loads((ROOT / "social_media_studio/data/knowledge_catalog.json").read_text(encoding="utf-8"))
    entries = {e["id"]: e for e in catalog["entries"]}
    assert entries["timed-text-integrity"]["status"] == "CANDIDATE_REQUIRES_REVALIDATION"
    assert (ROOT / entries["timed-text-integrity"]["ref"]).is_file()
    groups = {g["id"]: g for g in json.loads((ROOT / "social_media_studio/legacy/data/capabilities.json").read_text(encoding="utf-8"))["professional_capability_groups"]}
    def refs(group, demand):
        return groups[group]["demand_profiles"][demand]["knowledge_refs"]
    assert "timed-text-integrity" in refs("media_transform", "subtitles")
    assert "timed-text-integrity" in refs("understanding_research", "source_audio_transcription")
    assert "timed-text-integrity" not in refs("editorial_writing", "short_form_copy")
    assert "generation-governance" in refs("visual_design", "cover_design")
    assert "generation-governance" in refs("visual_design", "image_aspect_adaptation")
    assert "short-form-social-copy" in refs("platform_packaging", "cover_copy")


def test_rsi_reference_and_archive_first_guard_are_registered():
    import json
    catalog = json.loads((ROOT / "social_media_studio/data/knowledge_catalog.json").read_text(encoding="utf-8"))
    entries = {e["id"]: e for e in catalog["entries"]}
    entry = entries["recursive-self-improvement"]
    assert entry["status"] == "ACTIVE_REFERENCE"
    assert (ROOT / entry["ref"]).is_file()
    protocol = (ROOT / "skills/social-media-studio/references/self-learning.md").read_text(encoding="utf-8")
    assert "Archive-first retrieval and no redundant rework" in protocol
    assert "improvement mechanism" in protocol
    assert "matched model/tool/evaluator" in protocol
    assert "held-out tasks" in protocol
    assert "not, by itself, RSI" in protocol


def test_case_memory_must_be_bound_to_current_action_and_observable_check():
    policy = POLICY.read_text(encoding="utf-8")
    for token in (
        "Experience-to-action bridge",
        "source@version",
        "current decision or action changed/protected",
        "observable acceptance check",
        "Reading, citing, remembering or listing a case is never sufficient",
        "NOT_APPLIED_EXECUTION_LAPSE",
        "RETRIEVAL_MISS",
        "Repair the layer that actually failed",
    ):
        assert token in policy


def test_direct_session_skill_compares_retrieved_methods_with_actual_execution():
    skill_text = (ROOT / "skills/social-media-studio/SKILL.md").read_text(encoding="utf-8")
    for token in (
        "Bind retrieval to current action",
        "Execute from the map",
        "Compare after execution",
        "APPLIED_INEFFECTIVE",
        "NOT_APPLIED_EXECUTION_LAPSE",
        "Repair the responsible layer",
        "Native Skill selection and automatic execution in a fresh ChatGPT chat remain unverified",
    ):
        assert token in skill_text


def test_meta_improver_is_wired_to_existing_learning_and_evolution_capability():
    import json
    policy = json.loads((ROOT / "social_media_studio/legacy/data/capabilities.json").read_text(encoding="utf-8"))
    capability = next(x for x in policy["capabilities"] if x["capability_id"] == "learning_and_evolution")
    assert "recursive-self-improvement.md" in capability["executor_ref"]
    assert "self-learning.md §12" in capability["invocation_path"]
    assert "self-learning.md §13" in capability["invocation_path"]
    assert "method-to-current-action mapping" in capability["evidence_contract"]
    assert capability["safe_degraded_modes"] == ["CHAT_BRIDGED"]


def test_rsi_requires_the_modified_improver_to_be_reused_not_merely_saved():
    policy = POLICY.read_text(encoding="utf-8")
    rsi = (ROOT / "skills/social-media-studio/references/recursive-self-improvement.md").read_text(encoding="utf-8")
    for source in (policy, rsi):
        assert "modified procedure" in source or "modified improver" in source
        assert "subsequent" in source
        assert "matched" in source.lower()
        assert "held-out" in source.lower()
        assert "two distinct" in source.lower()
    assert "Do not claim" in policy
