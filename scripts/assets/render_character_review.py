"""Headless Blender import/render pass for PROJECT CODEX character candidates.

Imports the actual skinned GLB through Blender's glTF importer. Renders
front/side/rear rest-pose views plus selected rifle animation pose snapshots.
CPU Cycles avoids GPU/EGL requirements on hosted CI runners. This is a review
aid, not final art or animation approval.
"""
from __future__ import annotations

import json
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
    for action in list(bpy.data.actions):
        bpy.data.actions.remove(action)
    bpy.context.view_layer.update()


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
    mins = Vector(tuple(min(p[i] for p in points) for i in range(3)))
    maxs = Vector(tuple(max(p[i] for p in points) for i in range(3)))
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


def render_candidate(glb: Path, gender: str, out_dir: Path):
    reset_scene()
    imported = imported_objects(glb)
    bpy.context.view_layer.update()

    mins, maxs = world_bounds(imported)
    center = (mins + maxs) * 0.5
    dimensions = maxs - mins
    height = max(float(dimensions.z), 1.0)
    width = max(float(dimensions.x), 0.5)
    depth = max(float(dimensions.y), 0.5)

    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 800
    scene.render.resolution_y = 1200
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.film_transparent = False
    if scene.world:
        scene.world.color = (0.055, 0.065, 0.08)

    bpy.ops.mesh.primitive_plane_add(size=max(5.0, height * 5), location=(center.x, center.y, mins.z))
    floor = bpy.context.object
    floor.name = "ReviewFloor"
    floor_mat = bpy.data.materials.new("NeutralReviewFloor")
    floor_mat.diffuse_color = (0.12, 0.14, 0.17, 1)
    floor.data.materials.append(floor_mat)

    target = (center.x, center.y, mins.z + height * 0.52)
    add_area_light("Key", (center.x + height * 1.2, center.y - height * 1.8, mins.z + height * 1.8), 750, height * 1.2, target)
    add_area_light("Fill", (center.x - height * 1.5, center.y - height * 0.8, mins.z + height * 1.1), 300, height * 1.4, target)
    add_area_light("Rim", (center.x + height * 0.3, center.y + height * 1.5, mins.z + height * 1.7), 500, height, target)

    camera_data = bpy.data.cameras.new("ReviewCamera")
    camera = bpy.data.objects.new("ReviewCamera", camera_data)
    bpy.context.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    # Fit the projected character width, not its full 3-axis bounding-box diagonal.
    camera.data.ortho_scale = max(width, depth) * 1.20

    views = {
        "front": Vector((center.x, center.y - height * 3.5, target[2])),
        "side": Vector((center.x + height * 3.5, center.y, target[2])),
        "rear": Vector((center.x, center.y + height * 3.5, target[2])),
    }
    for view, position in views.items():
        camera.location = position
        camera.rotation_euler = (Vector(target) - position).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = str(out_dir / f"{gender}_{view}.png")
        bpy.ops.render.render(write_still=True)

    armatures = [obj for obj in imported if obj.type == "ARMATURE"]
    mesh_objects = [obj for obj in imported if obj.type == "MESH"]
    action_snapshots = []
    if armatures:
        rig = armatures[0]
        rig.animation_data_create()
        camera.location = views["front"]
        camera.rotation_euler = (Vector(target) - camera.location).to_track_quat("-Z", "Y").to_euler()
        for action_name, slug in (
            ("Rifle idle (low ready)", "rifle_idle"),
            ("Rifle aim idle", "rifle_aim"),
            ("Rifle reload", "rifle_reload"),
        ):
            action = bpy.data.actions.get(action_name)
            if action is None:
                action_snapshots.append({"action": action_name, "status": "missing"})
                continue
            rig.animation_data.action = action
            start, end = action.frame_range
            frame = max(0, round((start + end) * 0.5))
            scene.frame_set(frame)
            bpy.context.view_layer.update()
            filename = f"{gender}_{slug}.png"
            scene.render.filepath = str(out_dir / filename)
            bpy.ops.render.render(write_still=True)
            action_snapshots.append({"action": action_name, "frame": frame, "file": filename, "status": "rendered"})
        rig.animation_data.action = None
        scene.frame_set(0)

    actions = sorted(action.name for action in bpy.data.actions)
    materials = sorted({mat.name for obj in mesh_objects for mat in obj.data.materials if mat})
    images = sorted({
        node.image.name
        for material in bpy.data.materials
        if material.use_nodes and material.node_tree
        for node in material.node_tree.nodes
        if node.type == "TEX_IMAGE" and node.image
    })
    report = {
        "candidate": gender,
        "source_file": glb.name,
        "blender_version": bpy.app.version_string,
        "render_engine": "Cycles CPU",
        "render_samples": scene.cycles.samples,
        "mesh_objects": len(mesh_objects),
        "armature_objects": len(armatures),
        "vertex_count": sum(len(obj.data.vertices) for obj in mesh_objects),
        "polygon_count": sum(len(obj.data.polygons) for obj in mesh_objects),
        "material_count": len(materials),
        "materials": materials,
        "image_texture_count": len(images),
        "image_textures": images,
        "action_count": len(actions),
        "action_names": actions,
        "animation_pose_snapshots": action_snapshots,
        "dimensions_blender_units": [round(float(value), 4) for value in dimensions],
        "bounds_min": [round(float(value), 4) for value in mins],
        "bounds_max": [round(float(value), 4) for value in maxs],
        "rest_pose_renders": [f"{gender}_{view}.png" for view in views],
        "limitations": [
            "Animation snapshots show one midpoint frame per selected clip, not full playback.",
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
