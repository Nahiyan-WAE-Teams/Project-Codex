#!/usr/bin/env python3
"""Structural acceptance check for generated PROJECT CODEX character candidates.

This does not approve visual quality, licence title, animation quality, Godot
compatibility, first-person arms, or Android performance.
"""
from __future__ import annotations

import json
import struct
import sys
from pathlib import Path

GLB_JSON_CHUNK = 0x4E4F534A
EXPECTED = ("operative_male_candidate", "operative_female_candidate")


def read_glb(path: Path) -> dict:
    data = path.read_bytes()
    if len(data) < 20:
        raise ValueError(f"{path.name}: file too small for GLB")
    magic, version, total_length = struct.unpack_from("<4sII", data, 0)
    if magic != b"glTF" or version != 2:
        raise ValueError(f"{path.name}: invalid GLB 2.0 header")
    if total_length != len(data):
        raise ValueError(f"{path.name}: header length {total_length} != file length {len(data)}")

    offset = 12
    document = None
    while offset + 8 <= len(data):
        chunk_length, chunk_type = struct.unpack_from("<II", data, offset)
        offset += 8
        chunk = data[offset:offset + chunk_length]
        if len(chunk) != chunk_length:
            raise ValueError(f"{path.name}: truncated GLB chunk")
        if chunk_type == GLB_JSON_CHUNK:
            document = json.loads(chunk.decode("utf-8").rstrip(" \t\r\n\0"))
            break
        offset += chunk_length

    if document is None:
        raise ValueError(f"{path.name}: missing JSON chunk")
    return document


def inspect(path: Path) -> dict:
    doc = read_glb(path)
    nodes = doc.get("nodes", [])
    meshes = doc.get("meshes", [])
    skins = doc.get("skins", [])
    animations = doc.get("animations", [])
    materials = doc.get("materials", [])
    textures = doc.get("textures", [])
    accessors = doc.get("accessors", [])

    joint_count = max((len(s.get("joints", [])) for s in skins), default=0)
    joint_names = {n.get("name", "") for n in nodes}
    has_weapon_socket = "WeaponR" in joint_names or any(
        "WeaponR" in n.get("name", "") for n in nodes
    )

    skinned_primitives = 0
    vertex_count = 0
    triangle_count = 0
    for mesh in meshes:
        for primitive in mesh.get("primitives", []):
            attrs = primitive.get("attributes", {})
            if "JOINTS_0" in attrs and "WEIGHTS_0" in attrs:
                skinned_primitives += 1
            position_index = attrs.get("POSITION")
            if isinstance(position_index, int) and position_index < len(accessors):
                vertex_count += int(accessors[position_index].get("count", 0))
            index_index = primitive.get("indices")
            if isinstance(index_index, int) and index_index < len(accessors):
                triangle_count += int(accessors[index_index].get("count", 0)) // 3
            elif isinstance(position_index, int) and position_index < len(accessors):
                triangle_count += int(accessors[position_index].get("count", 0)) // 3

    if not skins or joint_count < 40:
        raise ValueError(f"{path.name}: expected a full game skeleton; found {joint_count} joints")
    if skinned_primitives < 1:
        raise ValueError(f"{path.name}: no JOINTS_0/WEIGHTS_0 skinned primitive")
    if not animations:
        raise ValueError(f"{path.name}: no animation clips exported")
    if not has_weapon_socket:
        raise ValueError(f"{path.name}: WeaponR socket not found")
    if not meshes or not vertex_count or not triangle_count:
        raise ValueError(f"{path.name}: mesh geometry is missing or empty")

    return {
        "file": path.name,
        "bytes": path.stat().st_size,
        "nodes": len(nodes),
        "meshes": len(meshes),
        "vertices": vertex_count,
        "triangles": triangle_count,
        "materials": len(materials),
        "textures": len(textures),
        "skins": len(skins),
        "joints": joint_count,
        "skinned_primitives": skinned_primitives,
        "animation_count": len(animations),
        "animation_names": [a.get("name", "") for a in animations],
        "weapon_socket": has_weapon_socket,
    }


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: validate_character_glb.py OUTPUT_DIR", file=sys.stderr)
        return 2
    out = Path(sys.argv[1])
    files = sorted(out.glob("*.glb"))
    if len(files) != 2:
        raise ValueError(f"expected exactly two GLB candidates, found {len(files)}")

    reports = [inspect(p) for p in files]
    names = " ".join(r["file"] for r in reports).lower()
    for expected in EXPECTED:
        if expected not in names:
            raise ValueError(f"expected candidate file containing {expected!r}")

    report = {
        "status": "STRUCTURAL_CHECKS_PASSED_NOT_VISUALLY_APPROVED",
        "candidates": reports,
        "limitations": [
            "Visual realism and male/female quality parity require human review.",
            "Tactical clothing fit and clipping require visual inspection.",
            "Animation names and quality require clip-by-clip review.",
            "WeaponR presence does not prove correct hand pose or weapon handling.",
            "No dedicated first-person arms/viewmodels are validated by this check.",
            "Godot import, LODs, materials, collisions and Android performance remain untested.",
        ],
    }
    (out / "candidate_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
