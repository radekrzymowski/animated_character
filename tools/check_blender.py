"""Non-destructive diagnostics. Run in Blender's Scripting workspace."""
import bpy
import sys
import json

addons = sorted(bpy.context.preferences.addons.keys())
report = {
    "blender": bpy.app.version_string,
    "python": sys.version.split()[0],
    "ffmpeg_available": bool(getattr(bpy.app.build_options, "codec_ffmpeg", False)),
    "mpfb_enabled": [name for name in addons if "mpfb" in name.lower()],
    "rigify_enabled": [name for name in addons if "rigify" in name.lower()],
}
print(json.dumps(report, indent=2, ensure_ascii=False))
# Does not change scene, render settings, install add-ons, or save files.
