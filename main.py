#!/usr/bin/env python3
# A warm family moment: Dad's Wi-Fi repair takes down the fridge too,
# Mom finds it funny, and dinner turns into ice cream while the
# appliance comes back to life. Kept to a single flowing line.

from pathlib import Path
import os


def build_scene():
    scene = "Dad tried to fix the Wi-Fi by unplugging everything, including the fridge. Mom just laughed, handed him the router manual, and said, 'You married into this family, not into IT.' We ate ice cream for dinner while the fridge rebooted."
    trimmed = scene.strip()
    ceiling = 280
    if not trimmed:
        raise ValueError("scene came out empty")
    if len(trimmed) > ceiling:
        raise ValueError(f"scene is {len(trimmed)} chars, cap is {ceiling}")
    if "\r" in trimmed or trimmed.count("\n") > 1:
        raise ValueError("scene may span at most two lines")
    trimmed.encode("utf-8")
    return trimmed


def save_scene():
    where = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    where.mkdir(parents=True, exist_ok=True)
    (where / "entry.txt").write_text(build_scene(), encoding="utf-8")


save_scene()
