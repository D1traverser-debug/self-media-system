"""Reusable editorial and platform packaging contracts.

Structural checking only. The text is authored by a human or a current, actual
session tool. This module does not publish, fact-check, infer CTR or judge art.
"""
from __future__ import annotations
import re
from typing import Any, Mapping

from .communication import CommunicationIntent, CommunicationIntentError

class EditorialContractError(ValueError):
    pass

PLATFORMS = frozenset({
    "X", "TIKTOK", "YOUTUBE", "DOUYIN", "WECHAT_CHANNELS",
    "TOUTIAO", "XIAOHONGSHU", "BILIBILI", "OTHER",
})
_LOCALE = re.compile(r"^[a-zA-Z]{2,3}(?:-[a-zA-Z0-9]{2,8})*$")
_ID = re.compile(r"^[a-zA-Z0-9][a-zA-Z0-9._-]{0,79}$")
_TAG = re.compile(r"^#[^\s#]+$")

def _text(value: Any, field: str, *, optional: bool = False) -> str | None:
    if value is None and optional:
        return None
    if not isinstance(value, str) or not value.strip():
        raise EditorialContractError(f"{field} must be nonempty text")
    return value.strip()

def _identifier(value: Any, field: str) -> str:
    if not isinstance(value, str) or not _ID.fullmatch(value):
        raise EditorialContractError(f"{field} needs a safe stable ID")
    return value

def _locale(value: Any) -> str:
    if not isinstance(value, str) or not _LOCALE.fullmatch(value):
        raise EditorialContractError("locale must be an explicit BCP47-like language tag")
    return value

def _norm(text: str) -> str:
    return "".join(ch.casefold() for ch in text if ch.isalnum())

def _tags(value: Any) -> list[str]:
    if not isinstance(value, list):
        raise EditorialContractError("hashtags must be an explicit list")
    if any(not isinstance(x, str) or not _TAG.fullmatch(x) for x in value):
        raise EditorialContractError("hashtags need leading # and no whitespace")
    if len({x.casefold() for x in value}) != len(value):
        raise EditorialContractError("duplicate hashtags")
    return list(value)


def _source_refs(value: Any, field: str = "source_refs") -> list[str]:
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise EditorialContractError(f"{field} must be a list of source identities")
    if len(value) != len(set(value)):
        raise EditorialContractError(f"{field} must not contain duplicates")
    return list(value)


def _communication(value: Any) -> CommunicationIntent | None:
    if value is None:
        return None
    try:
        return CommunicationIntent.from_mapping(value)
    except CommunicationIntentError as exc:
        raise EditorialContractError(str(exc)) from exc


def _communication_fields(value: CommunicationIntent | None) -> dict[str, Any]:
    return {"communication_intent": value.as_dict() if value else None}


def inspect_short_copy(data: Mapping[str, Any]) -> dict[str, Any]:
    """Validate a standalone short text without imposing a length, CTA or media pipeline."""
    allowed = {
        "schema_version", "text", "platform", "platform_name", "locale",
        "content_intent", "call_to_action", "source_refs", "communication_intent",
    }
    if not isinstance(data, Mapping) or data.get("schema_version") != "1.0":
        raise EditorialContractError("short copy needs schema_version 1.0")
    unknown = set(data) - allowed
    if unknown:
        raise EditorialContractError(f"unknown short-copy fields: {sorted(unknown)}")
    text = _text(data.get("text"), "text")
    platform = data.get("platform")
    if platform not in PLATFORMS:
        raise EditorialContractError("unknown platform; use OTHER with an explicit platform name")
    platform_name = _text(data.get("platform_name"), "platform_name") if platform == "OTHER" else None
    if platform != "OTHER" and data.get("platform_name") is not None:
        raise EditorialContractError("platform_name is only valid with platform OTHER")
    locale = _locale(data.get("locale"))
    content_intent = _text(data.get("content_intent"), "content_intent")
    call_to_action = _text(data.get("call_to_action"), "call_to_action", optional=True)
    if call_to_action and _norm(call_to_action) == _norm(text):
        raise EditorialContractError("call_to_action cannot repeat the short-copy text")
    source_refs = _source_refs(data.get("source_refs", []))
    communication_intent = _communication(data.get("communication_intent"))
    if communication_intent and not set(communication_intent.grounding_refs).issubset(set(source_refs)):
        raise EditorialContractError("communication_intent grounding_refs must resolve through source_refs")
    return {
        "schema_version": "1.0", "text": text, "platform": platform,
        "platform_name": platform_name, "locale": locale,
        "content_intent": content_intent, "call_to_action": call_to_action,
        "source_refs": source_refs, **_communication_fields(communication_intent),
        "structural_status": "PASS", "creative_quality_verified": False,
        "semantic_accuracy_verified": False, "native_language_verified": False,
        "platform_spec_current_verified": False, "publication_authorized": False,
    }

def inspect_platform_package(data: Mapping[str, Any], *, protected_fields: Mapping[str, Any] | None = None) -> dict[str, Any]:
    if not isinstance(data, Mapping) or data.get("schema_version") != "1.0":
        raise EditorialContractError("platform package needs schema_version 1.0")
    intent = _text(data.get("content_intent"), "content_intent")
    communication_intent = _communication(data.get("communication_intent"))
    variants = data.get("variants")
    if not isinstance(variants, list) or not variants:
        raise EditorialContractError("platform package must contain platform variants")
    # Caller supplies exact protected values from the frozen prior selection,
    # not a lock generated by the candidate itself. Compare raw values before
    # normalization, preserving whitespace, order, and absent/None distinction.
    locks = {} if protected_fields is None else protected_fields
    lockable = {"title", "description", "cover_copy", "call_to_action", "hashtags"}
    if not isinstance(locks, Mapping) or any(
        not isinstance(k, str) or not isinstance(v, Mapping) or not v or not set(v) <= lockable
        for k, v in locks.items()
    ):
        raise EditorialContractError("protected_fields must map variant IDs to exact protected public fields")
    results = []
    seen = set()
    for v in variants:
        if not isinstance(v, Mapping):
            raise EditorialContractError("each variant must be an object")
        identifier = _identifier(v.get("variant_id"), "variant_id")
        if identifier in seen:
            raise EditorialContractError("duplicate platform variant identity")
        seen.add(identifier)
        for field, value in locks.get(identifier, {}).items():
            if field not in v or v[field] != value:
                raise EditorialContractError(f"protected public field changed: {identifier}.{field}")
        platform = v.get("platform")
        if platform not in PLATFORMS:
            raise EditorialContractError("unknown platform; use OTHER with an explicit platform name")
        if platform == "OTHER" and not isinstance(v.get("platform_name"), str):
            raise EditorialContractError("OTHER requires platform_name")
        locale = _locale(v.get("locale"))
        fields = {name: _text(v.get(name), name, optional=True)
                  for name in ("title", "description", "cover_copy", "call_to_action")}
        # Preserve exact protected text in the returned package as well as in
        # admission; ordinary unprotected fields retain existing normalization.
        for name in fields.keys() & locks.get(identifier, {}).keys():
            fields[name] = v[name]
        if not any(fields.values()):
            raise EditorialContractError("platform variant has no public text or cover copy")
        strings = [(name, _norm(text)) for name, text in fields.items() if text]
        if len({x[1] for x in strings}) != len(strings):
            raise EditorialContractError("title, description, cover_copy and call_to_action cannot repeat exactly")
        tags = _tags(v.get("hashtags", []))
        source_refs = _source_refs(v.get("source_refs", []))
        results.append({
            "variant_id": identifier, "platform": platform,
            "platform_name": v.get("platform_name") if platform == "OTHER" else None,
            "locale": locale, **fields, "hashtags": tags, "source_refs": list(source_refs),
            "semantic_distinctness_verified": False,
            "platform_spec_current_verified": False,
            "native_language_verified": False,
            "click_through_rate_observed": False,
        })
    if set(locks) - seen:
        raise EditorialContractError("protected platform variant missing")
    all_source_refs = {ref for item in results for ref in item["source_refs"]}
    if communication_intent and not set(communication_intent.grounding_refs).issubset(all_source_refs):
        raise EditorialContractError("communication_intent grounding_refs must resolve through variant source_refs")
    return {
        "schema_version": "1.0", "content_intent": intent,
        **_communication_fields(communication_intent), "variants": results,
        "structural_status": "PASS", "creative_quality_verified": False,
        "protected_field_check": "EXACT_VALUES_MATCH" if locks else "NOT_REQUESTED",
        "semantic_accuracy_verified": False, "publication_authorized": False,
        "no_automatic_posting": True,
    }

def inspect_long_article(data: Mapping[str, Any]) -> dict[str, Any]:
    if not isinstance(data, Mapping) or data.get("schema_version") != "1.0":
        raise EditorialContractError("long article needs schema_version 1.0")
    title = _text(data.get("title"), "article title")
    locale = _locale(data.get("locale"))
    kind = data.get("intent_kind")
    if kind not in {"ARGUMENT", "EXPLAINER", "NARRATIVE", "SATIRE", "REPORTAGE", "PERSONAL_ESSAY"}:
        raise EditorialContractError("article intent_kind must be explicit")
    body = data.get("body")
    sections = data.get("sections", [])
    if not isinstance(sections, list):
        raise EditorialContractError("article sections must be a list")
    if body is not None and not isinstance(body, str):
        raise EditorialContractError("body must be plain text")
    if not (isinstance(body, str) and body.strip()) and not sections:
        raise EditorialContractError("article must contain text body or sections")
    seen = set()
    for section in sections:
        if not isinstance(section, Mapping):
            raise EditorialContractError("article section must be an object")
        sid = _identifier(section.get("section_id"), "section_id")
        if sid in seen:
            raise EditorialContractError("duplicate article section ID")
        seen.add(sid)
        _text(section.get("body"), "section body")
    claims = data.get("factual_claims", [])
    if not isinstance(claims, list):
        raise EditorialContractError("factual_claims must be a list")
    claim_ids = set()
    claim_source_refs = set()
    for claim in claims:
        if not isinstance(claim, Mapping):
            raise EditorialContractError("factual claim must be an object")
        cid = _identifier(claim.get("claim_id"), "claim_id")
        if cid in claim_ids:
            raise EditorialContractError("duplicate factual claim")
        claim_ids.add(cid)
        _text(claim.get("statement"), "factual claim statement")
        refs = claim.get("source_refs", [])
        if not isinstance(refs, list) or any(not isinstance(x, str) or not x for x in refs):
            raise EditorialContractError("factual source refs must be a list")
        claim_source_refs.update(refs)
    communication_intent = _communication(data.get("communication_intent"))
    if communication_intent and not set(communication_intent.grounding_refs).issubset(claim_source_refs | claim_ids):
        raise EditorialContractError("communication_intent grounding_refs must resolve through article claim/source references")
    visual_slots = data.get("visual_slots", [])
    if not isinstance(visual_slots, list):
        raise EditorialContractError("visual_slots must be a list")
    for item in visual_slots:
        if not isinstance(item, Mapping):
            raise EditorialContractError("visual slot must be an object")
        sid = item.get("section_id")
        if sid is not None and sid not in seen:
            raise EditorialContractError("visual placement references unknown article section")
        _text(item.get("purpose"), "visual purpose")
    from .longform_evidence import inspect_editorial_trace
    try:
        editorial_trace = inspect_editorial_trace(data)
    except (ValueError, TypeError) as exc:
        raise EditorialContractError(str(exc)) from exc
    return {
        "editorial_trace": editorial_trace,
        "schema_version": "1.0", "title": title, "locale": locale,
        "intent_kind": kind, "section_count": len(sections),
        "factual_claim_count": len(claims), "visual_slot_count": len(visual_slots),
        **_communication_fields(communication_intent),
        "structural_status": "PASS", "fact_check_verified": False,
        "argument_quality_verified": False, "originality_verified": False,
        "native_language_verified": False, "owner_outcome_verified": False,
        "publication_authorized": False,
    }
