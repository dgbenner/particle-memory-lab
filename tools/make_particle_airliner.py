"""Airliner for Particle Memory Lab: same design as the tracker's airliner.glb,
with a rounder fuselage (16 sides) and posed for a camera looking down -Z:
top tilted 55° toward the viewer, nose turned 20° up-right. No spinning parts."""
import math, os, sys
FLEET_SCRIPT, OUT = sys.argv[-2], sys.argv[-1]
g = {"__name__": "fleet"}
exec(compile(open(FLEET_SCRIPT).read().replace("\nmain()", "\n"), FLEET_SCRIPT, "exec"), g)
import bpy
g["SIDES"] = 16
bpy.ops.wm.read_factory_settings(use_empty=True)
ob, tris = g["to_object"]("airliner", g["build"]("airliner", g["FLEET"]["airliner"]), g["material"]())
# Blender axes: glTF +Z (toward camera) is Blender -Y; glTF +Y (up) is Blender +Z.
ob.rotation_mode = "XYZ"
ob.rotation_euler = (math.radians(-55), 0, 0)          # tip the top toward the viewer
bpy.context.view_layer.update()
ob.matrix_world = __import__("mathutils").Matrix.Rotation(math.radians(20), 4, "Y").inverted() @ ob.matrix_world  # nose up-right on screen
g["export"](ob, OUT)
print("tris", tris, "bytes", os.path.getsize(OUT))
