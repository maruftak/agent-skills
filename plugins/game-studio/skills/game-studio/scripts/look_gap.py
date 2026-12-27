#!/usr/bin/env python3
"""Put numbers on the gap between a target picture and a real frame of your game.

  look_gap.py target.png frame.png

Needs Pillow (pip install pillow). The numbers point you at a problem. Your eyes decide.
"""
import argparse, json, sys

SIZE = (960, 540)


def measure(image):
    from PIL import ImageFilter, ImageStat
    im = image.convert("RGB").resize(SIZE)
    grey = im.convert("L")
    hist = grey.histogram()
    total = sum(hist)
    # strong colour: saturation above half in a pixel that is not almost black
    hue, sat, val = im.convert("HSV").split()
    lit = val.point(lambda v: 255 if v > 40 else 0)
    strong = sat.point(lambda s: 255 if s > 127 else 0)
    from PIL import ImageChops
    both = ImageChops.multiply(lit, strong).histogram()
    return {
        "brightness": round(ImageStat.Stat(grey).mean[0]),
        "very dark %": round(100 * sum(hist[:64]) / total),
        "very bright %": round(100 * sum(hist[201:]) / total),
        "strong colour %": round(100 * both[255] / total),
        "colour strength": round(ImageStat.Stat(sat).mean[0] / 255, 2),
        "detail": round(ImageStat.Stat(grey.filter(ImageFilter.FIND_EDGES)).mean[0], 1),
    }


ADVICE = {
    "brightness": (15, "too bright: lower the main light, keep lamps", "too dark: raise the sky light a little"),
    "very dark %": (12, "too much black: add fill light or fog", "no real shadow: let some areas go dark"),
    "very bright %": (5, "too many bright areas: only what matters should shine", "nothing shines: add one bright thing"),
    "strong colour %": (5, "too much strong colour: keep it for one accent", "no accent: give the key thing a colour"),
    "colour strength": (.08, "colours too strong overall", "colours too weak overall"),
    "detail": (4, "too busy: calm the background", "too plain: add medium and small shapes near the camera"),
}


def compare(target, frame):
    rows = []
    for key, (limit, over, under) in ADVICE.items():
        gap = round(frame[key] - target[key], 2)
        rows.append({"measure": key, "target": target[key], "yours": frame[key], "gap": gap,
                     "advice": "close" if abs(gap) <= limit else over if gap > 0 else under})
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("target")
    p.add_argument("frame")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    try:
        from PIL import Image
    except ImportError:
        sys.exit("This needs Pillow: pip install pillow")
    rows = compare(measure(Image.open(a.target)), measure(Image.open(a.frame)))
    if a.json:
        print(json.dumps(rows, indent=2))
    else:
        for r in rows:
            print(f"{r['measure']:<16} target {r['target']:<6} yours {r['yours']:<6} {r['advice']}")


if __name__ == "__main__":
    main()
