"""Build a synthetic dolly zoom scene in a fresh Blender process."""
import argparse
from pathlib import Path
import sys
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from agent_toolkit.camera import dolly_zoom

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    output = args.output.resolve()
    if output.suffix.lower() != ".blend" or output.exists() or not output.parent.is_dir():
        raise ValueError("Choose a new .blend file in an existing directory")
    if bpy.data.filepath or not bpy.app.background or "--factory-startup" not in sys.argv:
        raise RuntimeError("Use a fresh background process with --factory-startup")
    scene = bpy.context.scene
    for obj in list(scene.objects):
        scene.collection.objects.unlink(obj) if obj.name in scene.collection.objects else None
        for collection in list(obj.users_collection):
            if collection in list(scene.collection.children):
                collection.objects.unlink(obj)
    def box(name, location, scale):
        bpy.ops.mesh.primitive_cube_add(size=2, location=location)
        obj = bpy.context.object
        obj.name = name
        obj.scale = scale
        return obj
    box("Subject", (0, 0, 1), (0.5, 0.5, 1))
    box("Ground", (0, 0, -0.1), (15, 15, 0.1))
    for x in (-3, 3):
        for y in (3, 6, 9):
            box("Background pillar", (x, y, 1.5), (0.3, 0.3, 1.5))
    bpy.ops.object.camera_add(location=(0, -4, 1))
    camera = bpy.context.object
    camera.rotation_euler = (Vector((0, 0, 1)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    scene.camera = camera
    for row in dolly_zoom(4, 8, 28, 49):
        camera.location.y = -row["distance_m"]
        camera.data.lens = row["focal_mm"]
        camera.keyframe_insert(data_path="location", frame=row["frame"])
        camera.data.keyframe_insert(data_path="lens", frame=row["frame"])
    bpy.ops.object.light_add(type="AREA", location=(2, -3, 6))
    light = bpy.context.object
    light.data.energy = 1000
    light.rotation_euler = (Vector((0, 0, 1)) - light.location).to_track_quat("-Z", "Y").to_euler()
    scene.frame_start, scene.frame_end = 1, 49
    scene.render.fps = 24
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    scene.render.resolution_percentage = 100
    scene.frame_set(1)
    bpy.ops.wm.save_as_mainfile(filepath=str(output))

if __name__ == "__main__":
    main()
