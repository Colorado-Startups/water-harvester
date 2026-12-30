#!/usr/bin/env python3
"""Headless Blender scene generator for Water Harvester scaling tiers.

Builds procedural anodized-navy (#001970, sRGB converted to linear RGB) frames,
solar-thermal collector plates (#FF5A36), zeolite/MOF sorbent beds (#F2B233),
and sky-cooled condenser / vapor elements (#14DFE0 / #38BDF8) for aqua_pod,
aqua_array, and aqua_station.

Run stdlib validation (CI default):
  python3 05_3d_vision/blender/generate_harvester_scenes.py --dry-run

Run in headless Blender (cloud runner or local Blender 4.x):
  blender --background --python 05_3d_vision/blender/generate_harvester_scenes.py -- --out build/
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

PALETTE = {
    "navy_frame": "#001970",
    "ground_light": "#F6F7FB",
    "teal_ink": "#006B72",
    "vapor_cyan": "#14DFE0",
    "water_sky": "#38BDF8",
    "solar_glow": "#FF5A36",
    "zeolite_gold": "#F2B233",
}

# (scale_xyz_meters, cartridge_count, has_brine_channel, crystallizer_towers)
SCENE_SPECS: dict[str, tuple[tuple[float, float, float], int, bool, int]] = {
    "aqua_pod": ((0.76, 0.56, 0.98), 2, False, 0),
    "aqua_array": ((2.40, 1.40, 1.85), 12, True, 0),
    "aqua_station": ((6.00, 4.20, 3.60), 48, True, 2),
}


def srgb_to_linear(channel: float) -> float:
    if channel <= 0.04045:
        return channel / 12.92
    return ((channel + 0.055) / 1.055) ** 2.4


def hex_to_linear_rgba(hex_color: str) -> tuple[float, float, float, float]:
    h = hex_color.lstrip("#")
    return (
        srgb_to_linear(int(h[0:2], 16) / 255.0),
        srgb_to_linear(int(h[2:4], 16) / 255.0),
        srgb_to_linear(int(h[4:6], 16) / 255.0),
        1.0,
    )


def validate_scenes() -> list[str]:
    errs: list[str] = []
    for name, (scale, cartridges, has_brine, towers) in SCENE_SPECS.items():
        if any(dim <= 0.0 for dim in scale):
            errs.append(f"{name}: all scale dimensions must be > 0")
        if cartridges < 1:
            errs.append(f"{name}: cartridge count must be >= 1")
        if name == "aqua_pod" and has_brine:
            errs.append("aqua_pod must remain dry-air potable capture only (no brine channel)")
        if name == "aqua_station" and towers < 2:
            errs.append("aqua_station requires >= 2 crystallizer towers")
    return errs


def build_blender_scenes(out_dir: Path) -> list[str]:
    import bpy  # imported lazily so --dry-run stays stdlib-only

    out_dir.mkdir(parents=True, exist_ok=True)
    exported: list[str] = []

    def make_mat(name: str, hex_c: str, metallic: float = 0.0, rough: float = 0.28, emission: float = 0.0):
        mat = bpy.data.materials.new(name=name)
        mat.use_nodes = True
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        rgba = hex_to_linear_rgba(hex_c)
        bsdf.inputs["Base Color"].default_value = rgba
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = rough
        if emission > 0.0 and "Emission Color" in bsdf.inputs:
            bsdf.inputs["Emission Color"].default_value = rgba
            bsdf.inputs["Emission Strength"].default_value = emission
        return mat

    for scene_name, (scale, _cartridges, has_brine, towers) in SCENE_SPECS.items():
        bpy.ops.wm.read_factory_settings(use_empty=True)
        navy = make_mat("NavyFrame", PALETTE["navy_frame"], metallic=0.65, rough=0.34)
        solar = make_mat("SolarAbsorber", PALETTE["solar_glow"], metallic=0.1, rough=0.22, emission=1.6)
        zeolite = make_mat("ZeoliteBed", PALETTE["zeolite_gold"], metallic=0.05, rough=0.45, emission=0.8)
        condenser = make_mat("RadiativeCondenser", PALETTE["teal_ink"], metallic=0.55, rough=0.3)
        water = make_mat("WaterTank", PALETTE["water_sky"], metallic=0.0, rough=0.18, emission=0.6)

        sx, sy, sz = scale
        # Base frame
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, 0.04))
        base = bpy.context.active_object
        base.scale = (sx, sy, 0.08)
        base.data.materials.append(navy)

        # Tilted solar collector housing
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, sz * 0.62))
        collector = bpy.context.active_object
        collector.scale = (sx * 0.86, sy * 0.72, 0.08)
        collector.rotation_euler = (math.radians(24.0), 0.0, 0.0)
        collector.data.materials.append(solar)

        # Layered zeolite / MOF sorbent tray
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 0.0, sz * 0.44))
        sorbent = bpy.context.active_object
        sorbent.scale = (sx * 0.78, sy * 0.64, sz * 0.1)
        sorbent.data.materials.append(zeolite)

        # Radiative condenser fin bank
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, sy * 0.38, sz * 0.28))
        cond = bpy.context.active_object
        cond.scale = (sx * 0.74, 0.08, sz * 0.36)
        cond.data.materials.append(condenser)

        # Potable tank
        bpy.ops.mesh.primitive_cylinder_add(radius=min(sx, sy) * 0.2, depth=sz * 0.3, location=(0.0, -sy * 0.16, sz * 0.18))
        tank = bpy.context.active_object
        tank.data.materials.append(water)

        if has_brine:
            # Physically isolated Track B solar interfacial brine channel
            bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, -sy * 0.68, 0.12))
            brine = bpy.context.active_object
            brine.scale = (sx * 0.9, sy * 0.22, 0.2)
            brine.data.materials.append(condenser)

        for idx in range(towers):
            offset_y = -sy * 0.25 + idx * (sy * 0.5)
            bpy.ops.mesh.primitive_cylinder_add(radius=0.36, depth=sz * 0.88, location=(sx * 0.66, offset_y, sz * 0.44))
            tower = bpy.context.active_object
            tower.data.materials.append(navy)

        glb_path = out_dir / f"{scene_name}.glb"
        bpy.ops.export_scene.gltf(filepath=str(glb_path), export_format="GLB")
        exported.append(str(glb_path))

    return exported


def main() -> int:
    raw_argv = sys.argv
    if "--" in raw_argv:
        raw_argv = raw_argv[raw_argv.index("--") + 1 :]
    else:
        raw_argv = raw_argv[1:]

    parser = argparse.ArgumentParser(description="Validate or export headless Blender Water Harvester scenes.")
    parser.add_argument("--dry-run", action="store_true", help="Validate palette, geometry specs, and track rules without Blender.")
    parser.add_argument("--out", type=Path, default=Path("build"), help="Output directory for GLB exports.")
    args = parser.parse_args(raw_argv)

    errs = validate_scenes()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if args.dry_run:
        print(
            json.dumps(
                {
                    "status": "ok",
                    "mode": "dry-run",
                    "palette": PALETTE,
                    "linear_navy": hex_to_linear_rgba(PALETTE["navy_frame"]),
                    "scenes": {
                        k: {
                            "scale_m": v[0],
                            "cartridges": v[1],
                            "has_brine_channel": v[2],
                            "crystallizer_towers": v[3],
                        }
                        for k, v in SCENE_SPECS.items()
                    },
                },
                indent=2,
            )
        )
        return 0

    exported = build_blender_scenes(args.out)
    print(json.dumps({"status": "ok", "mode": "build", "files": exported}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
