#!/usr/bin/env python3
"""Byte-pair encoding: learn merges from a corpus and tokenize with them.

Usage:
  bpe.py train --text "low lower lowest" --merges 10
  bpe.py train --text "low lower lowest" --merges 10 --json

Training counts adjacent character pairs weighted by word frequency, merges the
most frequent pair, and repeats. Ties are broken lexicographically so the result
is reproducible. The vocabulary starts from the characters present in the corpus.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter


class BpeError(ValueError):
    pass


def pair_counts(words: Counter[tuple[str, ...]]) -> Counter[tuple[str, str]]:
    counts: Counter[tuple[str, str]] = Counter()
    for word, freq in words.items():
        for left, right in zip(word, word[1:]):
            counts[(left, right)] += freq
    return counts


def merge_pair(word: tuple[str, ...], pair: tuple[str, str]) -> tuple[str, ...]:
    out, i = [], 0
    while i < len(word):
        if i + 1 < len(word) and (word[i], word[i + 1]) == pair:
            out.append(word[i] + word[i + 1])
            i += 2
        else:
            out.append(word[i])
            i += 1
    return tuple(out)


def train(text: str, merges: int) -> dict:
    words = text.split()
    if not words:
        raise BpeError("text is empty")
    if merges < 0:
        raise BpeError("merges must be non-negative")

    vocab_size = len({ch for word in words for ch in word})
    counts: Counter[tuple[str, ...]] = Counter(tuple(w) for w in words)
    learned: list[list[str]] = []

    for _ in range(merges):
        pairs = pair_counts(counts)
        if not pairs:
            break
        # Most frequent, then lexicographic for a deterministic tie-break.
        best = max(pairs.items(), key=lambda item: (item[1], item[0]))
        pair = best[0]
        learned.append([pair[0], pair[1]])
        counts = Counter({merge_pair(w, pair): f for w, f in counts.items()})
        vocab_size += 1

    tokenised = {word: list(merge_all(tuple(word), learned)) for word in words}
    total = sum(len(tokens) for tokens in tokenised.values())
    return {
        "merges": learned,
        "vocab_size": vocab_size,
        "tokens": tokenised,
        "total_tokens": total,
        "characters": sum(len(word) for word in words),
    }


def merge_all(word: tuple[str, ...], learned: list[list[str]]) -> tuple[str, ...]:
    for left, right in learned:
        word = merge_pair(word, (left, right))
    return word


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("train")
    p.add_argument("--text", required=True)
    p.add_argument("--merges", type=int, default=10)
    p.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = train(args.text, args.merges)
    except BpeError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(result, indent=2))
        return 0
    print(f"merges {len(result['merges'])}  vocab {result['vocab_size']}")
    print(f"tokens {result['total_tokens']} from {result['characters']} characters")
    for word, tokens in result["tokens"].items():
        print(f"  {word}: {' | '.join(tokens)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
