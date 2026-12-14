#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Product Photo Prompt Formula entry to /output/entry.txt.

Locked spec sheet: every photographic decision ships as a numeric default,
so a new product drops in with only the PRODUCT and COLOR words swapped.
"""
import os

ENTRY = (
    'FORMULA (swap 2 words): "Studio photo of [PRODUCT], [COLOR], centered, '
    "filling 85% of frame. Lighting: one softbox 45° left, 60cm away, soft "
    "shadow right. Background: seamless pure white #FFFFFF, no props, text "
    "or hands. Angle: eye-level three-quarter, camera 30cm away. Lens: "
    '85mm, f/8, whole product sharp. Style: clean catalog, true colors, '
    'square crop."\n'
    'EXAMPLE (only PRODUCT+COLOR changed): "Studio photo of a glass candle '
    "jar, amber, centered, filling 85% of frame. Lighting: one softbox 45° "
    "left, 60cm away, soft shadow right. Background: seamless pure white "
    "#FFFFFF, no props, text or hands. Angle: eye-level three-quarter, "
    "camera 30cm away. Lens: 85mm, f/8, whole product sharp. Style: clean "
    'catalog, true colors, square crop."'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
