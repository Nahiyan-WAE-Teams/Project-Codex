"""Headless Blender import/render pass for PROJECT CODEX character candidates.

Imports the actual skinned GLB through Blender's glTF importer and renders
front, side and rear views with materials enabled. This is a review aid only.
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
    engine_ids = [item.identifier for item in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
    scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engine_ids else "BLENDER_EEVEE"
    if hasattr(scene, "eevee"):
        scene.eevee.taa_render_samples = 48
    scene.render.resolution_x = 900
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
    add_area_light("Key", (center.x + height * 1.2, center.y - height * 1.8, mins.z + height * 1.8), 1800, height * 1.2, target)
    add_area_light("Fill", (center.x - height * 1.5, center.y - height * 0.8, mins.z + height * 1.1), 950, height * 1.4, target)
    add_area_light("Rim", (center.x + height * 0.3, center.y + height * 1.5, mins.z + height * 1.7), 1500, height, target)

    camera_data = bpy.data.cameras.new("ReviewCamera")
    camera = bpy.data.objects.new("ReviewCamera", camera_data)
    bpy.context.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = max(height * 1.20, width * 2.5, depth * 3.0)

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
    actions = sorted(action.name for action in bpy.data.actions)
    materials = sorted({mat.name for obj in mesh_objects for mat in obj.data.materials if mat})
    images = sorted({
        image.name
        for material in bpy.data.materials
        if material.use_nodes and material.node_tree
        for node in material.node_tree.nodes
        if node.type == "TEX_IMAGE" and node.image
        for image in [node.image]
    })
    report = {
        "candidate": gender,
        "source_file": glb.name,
        "blender_version": bpy.app.version_string,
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
        "dimensions_blender_units": [round(float(value), 4) for value in dimensions],
        "bounds_min": [round(float(value), 4) for value in mins],
        "bounds_max": [round(float(value), 4) for value in maxs],
        "renders": [f"{gender}_{view}.png" for view in views],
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
