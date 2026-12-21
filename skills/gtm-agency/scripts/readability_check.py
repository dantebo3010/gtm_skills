#!/usr/bin/env python3
"""Check hooks, headlines, and landing copy against the 3rd-Grade Readability litmus test."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

JARGON_TERMS = {
    "synergy",
    "synergistic",
    "leverage",
    "paradigm",
    "holistic",
    "ecosystem",
    "disruptive",
    "orchestrate",
    "streamline",
    "revolutionize",
    "next-generation",
    "best-in-class",
    "cutting-edge",
    "turnkey",
    "scalable",
    "empower",
    "optimize",
    "utilize",
    "methodology",
    "enterprise-grade",
    "value-add",
    "end-to-end",
    "seamless",
    "robust",
}

VOWEL_GROUP_RE = re.compile(r"[aeiouy]+", re.IGNORECASE)
WORD_RE = re.compile(r"[A-Za-z0-9']+")
SENTENCE_SPLIT_RE = re.compile(r"[.!?]+|\n+")


def count_syllables(word: str) -> int:
    cleaned = re.sub(r"[^a-z]", "", word.lower())
    if not cleaned:
        return 1
    if len(cleaned) <= 3:
        return 1
    if cleaned.endswith("e") and not cleaned.endswith(("le", "ye")):
        cleaned = cleaned[:-1]
    groups = VOWEL_GROUP_RE.findall(cleaned)
    return max(1, len(groups))


def strip_markdown(text: str) -> str:
    # Remove fenced code blocks and markdown formatting noise
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"^[#>*\-\d.\s]+", "", text, flags=re.MULTILINE)
    text = re.sub(r"[*_`~|]", "", text)
    return text.strip()


def analyze_text(raw_text: str, max_grade: float = 4.0) -> dict:
    clean = strip_markdown(raw_text)
    sentences = [s.strip() for s in SENTENCE_SPLIT_RE.split(clean) if WORD_RE.search(s)]
    words = WORD_RE.findall(clean)

    if not words:
        return {
            "passed": False,
            "error": "No analyzable words found.",
            "word_count": 0,
        }

    num_sentences = max(1, len(sentences))
    num_words = len(words)
    num_syllables = sum(count_syllables(w) for w in words)

    avg_words_per_sentence = num_words / num_sentences
    avg_syllables_per_word = num_syllables / num_words

    # Flesch-Kincaid Grade Level
    fk_grade = 0.39 * avg_words_per_sentence + 11.8 * avg_syllables_per_word - 15.59
    fk_grade = round(max(0.0, fk_grade), 2)

    lower_text = clean.lower()
    found_jargon = sorted(
        term for term in JARGON_TERMS if re.search(rf"\b{re.escape(term)}\b", lower_text)
    )
    complex_words = sorted(
        {w.lower() for w in words if count_syllables(w) >= 3 and len(w) >= 8}
    )

    passed = fk_grade <= max_grade and len(found_jargon) == 0
    verdict = (
        "IDEAL (<= 3.5)"
        if fk_grade <= 3.5 and not found_jargon
        else ("PASS" if passed else "REWRITE REQUIRED")
    )

    return {
        "passed": passed,
        "verdict": verdict,
        "flesch_kincaid_grade": fk_grade,
        "target_max_grade": max_grade,
        "word_count": num_words,
        "sentence_count": num_sentences,
        "avg_words_per_sentence": round(avg_words_per_sentence, 2),
        "avg_syllables_per_word": round(avg_syllables_per_word, 2),
        "jargon_flags": found_jargon,
        "complex_words": complex_words[:15],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Audit hooks and copy against the 3rd-grade readability standard."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text", help="Inline text/hook to check.")
    group.add_argument("--file", help="Path to markdown or text file to check.")
    parser.add_argument(
        "--max-grade",
        type=float,
        default=4.0,
        help="Maximum passing Flesch-Kincaid Grade Level (default: 4.0; ideal <= 3.5).",
    )
    args = parser.parse_args(argv)

    raw_text = args.text if args.text is not None else Path(args.file).read_text(encoding="utf-8")
    result = analyze_text(raw_text, max_grade=args.max_grade)
    print(json.dumps(result, indent=2))
    return 0 if result.get("passed") else 1


if __name__ == "__main__":
    sys.exit(main())
