"""Detects polarity contradictions across multi-step reasoning statements."""

from __future__ import annotations

import re


def check_step_consistency(statements: list[str]) -> dict:
    """Flag pairs of statements that assert opposite truth values on the same subject."""
    positives: dict[str, str] = {}
    negatives: dict[str, str] = {}
    contradictions: list[dict] = []

    for stmt in statements:
        clean = stmt.strip()
        neg_match = re.match(r"^([a-z0-9_ ]+?)\s+is\s+not\s+([a-z0-9_ ]+)$", clean, re.IGNORECASE)
        pos_match = re.match(r"^([a-z0-9_ ]+?)\s+is\s+([a-z0-9_ ]+)$", clean, re.IGNORECASE)
        if neg_match:
            subj, pred = neg_match.group(1).strip().lower(), neg_match.group(2).strip().lower()
            negatives[f"{subj}::{pred}"] = clean
        elif pos_match:
            subj, pred = pos_match.group(1).strip().lower(), pos_match.group(2).strip().lower()
            positives[f"{subj}::{pred}"] = clean

    for key in sorted(set(positives) & set(negatives)):
        contradictions.append({"key": key, "positive": positives[key], "negative": negatives[key]})

    return {"consistent": len(contradictions) == 0, "contradictions": contradictions}
