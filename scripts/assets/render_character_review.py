"""Headless Blender import/render pass for PROJECT CODEX character candidates.

This is a visual-inspection aid, not an approval or gameplay test. It imports the
actual skinned GLB through Blender's glTF importer and renders three views per
candidate with materials enabled.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector


def args_after_separator():
    argv = sys.argv
    if "--" not in argv:
        raise SystemExit("Expected: blender ... -- female.glb male.glb output_dir")
    args = argv[argv.index("--") + 1:]
    if len(args) != 3:
        raise SystemExit("Expected exactly three arguments: female.glb male.glb output_dir")
    return Path(args[0]), Path(args[1]), Path(args[2])


def reset_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.meshes, bpy.data.curves, bpy.data.materials, bpy.data.cameras, bpy.data.lights, bpy.data.actions, bpy.data.armatures):
        pass


def imported_objects(path: Path):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    return [obj for obj in bpy.data.objects if obj not in before]


def world_bounds(objects):
    points = []
    for obj in objects:
        if obj.type != "MESH":
            continue
        for corner in obj.bound_box:
            points.append(obj.matrix_world @ Vector(corner))
    if not points:
        raise RuntimeError("No mesh bounds found after GLB import")
    mins = Vector((min(p[i] for p in points) for i in range(3)))
    maxs = Vector((max(p[i] for p in points) for i in range(3)))
    return mins, maxs


def add_area_light(name, location, energy, size, target):
    data = bpy.data.lights.new(name=name, type="AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def render_candidate(glb: Path, gender: str, out_dir: Path):
    reset_scene()
    imported = imported_objects(glb)
    bpy.context.view_layer.update()

    mins, maxs = world_bounds(imported)
    center = (mins + maxs) * 0.5
    dimensions = maxs - mins
    height = max(dimensions.z, 1.0)
    width = max(dimensions.x, 0.5)
    depth = max(dimensions.y, 0.5)

    # Keep the source model in its imported rest pose. Do not fake animation approval.
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items.keys() else "BLENDER_EEVEE"
    scene.eevee.taa_render_samples = 48 if hasattr(scene, "eevee") else 0
    scene.render.resolution_x = 900
    scene.render.resolution_y = 1200
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    scene.world.color = (0.055, 0.065, 0.08)

    # Neutral floor for foot contact and scale judgement.
    bpy.ops.mesh.primitive_plane_add(size=max(5.0, height * 5), location=(center.x, center.y, mins.z))
    floor = bpy.context.object
    floor.name = "ReviewFloor"
    floor_mat = bpy.data.materials.new("NeutralReviewFloor")
    floor_mat.diffuse_color = (0.12, 0.14, 0.17, 1)
    floor.data.materials.append(floor_mat)

    target = (center.x, center.y, mins.z + height * 0.52)
    add_area_light("Key", (center.x + height*1.2, center.y - height*1.8, mins.z + height*1.8), 1800, height*1.2, target)
    add_area_light("Fill", (center.x - height*1.5, center.y - height*0.8, mins.z + height*1.1), 950, height*1.4, target)
    add_area_light("Rim", (center.x + height*0.3, center.y + height*1.5, mins.z + height*1.7), 1500, height, target)

    camera_data = bpy.data.cameras.new("ReviewCamera")
    camera = bpy.data.objects.new("ReviewCamera", camera_data)
    bpy.context.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = max(height * 1.20, width * 2.5, depth * 3.0)
    camera.data.lens = 55

    # GLB importer maps the character upright in Blender's Z-up scene.
    views = {
        "front": Vector((center.x, center.y - height*3.5, target[2])),
        "side": Vector((center.x + height*3.5, center.y, target[2])),
        "rear": Vector((center.x, center.y + height*3.5, target[2])),
    }
    for view, position in views.items():
        camera.location = position
        camera.rotation_euler = (Vector(target) - position).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = str(out_dir / f"{gender}_{view}.png")
        bpy.ops.render.render(write_still=True)

    armatures = [o for o in imported if o.type == "ARMATURE"]
    mesh_objects = [o for o in imported if o.type == "MESH"]
    actions = sorted({a.name for a in bpy.data.actions})
    materials = sorted({m.name for o in mesh_objects for m in o.data.materials if m})
    textures = sorted({im.name for m in bpy.data.materials for im in m.texture_slots if False}) if False else []
    report = {
        "candidate": gender,
        "source_file": glb.name,
        "blender_version": bpy.app.version_string,
        "mesh_objects": len(mesh_objects),
        "armature_objects": len(armatures),
        "vertex_count": sum(len(o.data.vertices) for o in mesh_objects),
        "polygon_count": sum(len(o.data.polygons) for o in mesh_objects),
        "materials": materials,
        "material_count": len(materials),
        "action_count": len(actions),
        "action_names": actions,
        "dimensions_blender_units": [round(float(v), 4) for v in dimensions],
        "bounds_min": [round(float(v), 4) for v in mins],
        "bounds_max": [round(float(v), 4) for v in maxs],
        "renders": [f"{gender}_{v}.png" for v in views],
        "limitations": [
            "Rest-pose render only; animation quality still requires clip playback review.",
            "No Godot import or Android performance validation.",
            "A rendered preview is not final art approval.",
        ],
    }
    (out_dir / f"{gender}_blender_import_report.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


def main():
    female, male, out_dir = args_after_separator()
    out_dir.mkdir(parents=True, exist_ok=True)
    for glb, gender in ((female, "female"), (male, "male")):
        if not glb.is_file():
            raise FileNotFoundError(glb)
        render_candidate(glb, gender, out_dir)


if __name__ == "__main__":
    main()
