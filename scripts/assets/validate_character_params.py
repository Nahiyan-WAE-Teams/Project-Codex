#!/usr/bin/env python3
"""Validate matched PROJECT CODEX male/female generation parameters."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "assets" / "character-generation"
MALE = BASE / "operative_male.params.json"
FEMALE = BASE / "operative_female.params.json"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def main():
    male, female = load(MALE), load(FEMALE)
    errors = []
    if male.get("name") != "operative_male_candidate":
        errors.append("male candidate name mismatch")
    if female.get("name") != "operative_female_candidate":
        errors.append("female candidate name mismatch")
    if male.get("gender") != 1 or female.get("gender") != 0:
        errors.append("generator gender values must be male=1 and female=0")

    shared = [
        "age", "height", "outfit", "top", "bottom", "shoes",
        "accessories", "weapon", "rig", "faceBones", "restPose",
        "animations", "faceShapes", "speechShapes",
    ]
    for key in shared:
        if male.get(key) != female.get(key):
            errors.append(f"shared production setting differs: {key}")

    required = {
        "outfit": "none",
        "top": "fatigue_shirt",
        "bottom": "fatigue_pants",
        "shoes": "combat_boots",
        "accessories": ["tactical_vest", "helmet", "belt"],
        "weapon": "rifle",
        "rig": "game",
        "animations": True,
        "faceBones": True,
        "faceShapes": True,
    }
    for key, expected in required.items():
        if male.get(key) != expected:
            errors.append(f"male {key} must be {expected!r}")
        if female.get(key) != expected:
            errors.append(f"female {key} must be {expected!r}")

    if female.get("facialHair") != "none":
        errors.append("female facialHair must be none")
    if male.get("facialHair") != "stubble":
        errors.append("male facialHair must be stubble")

    if errors:
        print("\n".join(f"FAIL: {e}" for e in errors), file=sys.stderr)
        return 1
    print("Matched male/female character parameter checks passed.")
    print("Identity differs; age, tactical outfit, equipment, weapon, rig and animation settings match.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
