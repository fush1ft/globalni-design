#!/usr/bin/env python3
"""Rank the 10 graphic design styles for a project brief.

Usage:
  score.py E F L H R C A X [--top 5] [--log ../usage-log.md]
Axes (1-5), see SKILL.md playbook:
  E energie (1 klidné .. 5 hlučné)       F formálnost
  L luxus / prémiovost                   H hravost / humor
  R retro vazba (1 dnešek .. 5 historie) C nároky na čitelnost, data, funkci
  A mladé publikum (1 starší .. 5 mladé) X odvaha / experiment
"""
import argparse, os, re

AXES = "EFLHRCAX"
WEIGHT = dict(E=1.0, F=1.0, L=1.0, H=1.0, R=0.8, C=1.6, A=0.8, X=1.0)
PROFILES = {
    "01-bauhaus":         dict(E=3, F=3, L=2, H=2, R=4, C=4, A=3, X=3),
    "02-minimalismus":    dict(E=1, F=4, L=4, H=1, R=1, C=5, A=3, X=1),
    "03-art-deco":        dict(E=3, F=5, L=5, H=1, R=5, C=3, A=2, X=2),
    "04-pop-art":         dict(E=5, F=1, L=1, H=5, R=4, C=3, A=5, X=3),
    "05-swiss":           dict(E=2, F=4, L=3, H=1, R=3, C=5, A=3, X=2),
    "06-psychedelie":     dict(E=5, F=1, L=1, H=4, R=5, C=1, A=4, X=5),
    "07-postmodernismus": dict(E=5, F=1, L=1, H=5, R=4, C=2, A=5, X=4),
    "08-brutalismus":     dict(E=4, F=2, L=2, H=2, R=1, C=2, A=5, X=5),
    "09-flat":            dict(E=3, F=2, L=1, H=3, R=1, C=5, A=4, X=1),
    "10-soucasny":        dict(E=4, F=2, L=3, H=3, R=1, C=3, A=5, X=4),
}
RECENT_PENALTY = 2.5  # per appearance in the last 3 logged picks; keeps choices varied


def recent_picks(log_path, n=3):
    if not log_path or not os.path.exists(log_path):
        return []
    picks = re.findall(r"\|\s*(\d\d-[a-z-]+)\s*\|", open(log_path, encoding="utf-8").read())
    return picks[-n:]


def rank(brief, recent=()):
    out = []
    for slug, p in PROFILES.items():
        fit = sum(WEIGHT[a] * (4 - abs(brief[a] - p[a])) for a in AXES)
        # hard constraint: legibility-critical project vs. illegible style
        if brief["C"] >= 4 and p["C"] <= 2:
            fit -= 6
        fit -= RECENT_PENALTY * list(recent).count(slug)
        out.append((round(fit, 2), slug))
    return sorted(out, reverse=True)


def _selfcheck():
    data_app = dict(E=2, F=4, L=2, H=1, R=1, C=5, A=3, X=1)
    top = [s for _, s in rank(data_app)[:3]]
    assert top[0] in ("02-minimalismus", "05-swiss", "09-flat"), top
    assert "06-psychedelie" not in [s for _, s in rank(data_app)[:7]]
    festival = dict(E=5, F=1, L=1, H=5, R=4, C=2, A=5, X=4)
    assert rank(festival)[0][1] in ("07-postmodernismus", "04-pop-art", "06-psychedelie")
    # recency penalty can demote the winner
    w = rank(festival)[0][1]
    assert rank(festival, recent=[w, w, w])[0][1] != w or len(PROFILES) == 1


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("values", nargs="*", type=int)
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--log", default=os.path.join(os.path.dirname(__file__), "..", "usage-log.md"))
    ap.add_argument("--selfcheck", action="store_true")
    a = ap.parse_args()
    if a.selfcheck:
        _selfcheck(); print("selfcheck ok"); raise SystemExit
    if len(a.values) != 8 or not all(1 <= v <= 5 for v in a.values):
        ap.error("need 8 values 1-5 in order E F L H R C A X")
    brief = dict(zip(AXES, a.values))
    rec = recent_picks(a.log)
    if rec:
        print("recent picks (penalised):", ", ".join(rec))
    for i, (score, slug) in enumerate(rank(brief, rec)[: a.top], 1):
        print(f"{i}. {slug:20s} {score}")
