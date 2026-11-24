#!/usr/bin/env python3
"""Inspect actual PNG exports without changing their pixels. Requires Pillow."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    sys.exit("Потрібен Pillow у середовищі Python для перевірки PNG.")


def inspect_png(path, require_transparency=False):
    result = {"path": str(path.resolve())}
    errors = []
    try:
        payload = path.read_bytes()
        with Image.open(path) as source:
            source.load()
            result.update(
                format=source.format,
                size=list(source.size),
                mode=source.mode,
                bytes=len(payload),
                sha256=hashlib.sha256(payload).hexdigest(),
            )
            if source.format != "PNG":
                errors.append("Файл не є PNG.")
            has_alpha = "A" in source.getbands() or "transparency" in source.info
            result["has_alpha"] = has_alpha
            if has_alpha:
                alpha = source.convert("RGBA").getchannel("A")
                histogram = alpha.histogram()
                result.update(
                    alpha_extrema=list(alpha.getextrema()),
                    fully_transparent_pixels=histogram[0],
                    partially_transparent_pixels=sum(histogram[1:255]),
                    fully_opaque_pixels=histogram[255],
                    alpha_nonzero_bbox=alpha.getbbox(),
                )
                if alpha.getbbox() is None:
                    errors.append("Зображення повністю прозоре.")
                if require_transparency and histogram[0] == 0:
                    errors.append("Немає повністю прозорих областей для окремого ассета.")
            elif require_transparency:
                errors.append("Немає alpha-прозорості.")
    except (OSError, ValueError) as exc:
        errors.append(str(exc))
    result["errors"] = errors
    result["passed"] = not errors
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-transparency", action="store_true")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    results = [inspect_png(path, args.require_transparency) for path in args.files]
    print(json.dumps({"files": results}, ensure_ascii=False, indent=2))
    return 0 if all(row["passed"] for row in results) else 1


if __name__ == "__main__":
    sys.exit(main())
