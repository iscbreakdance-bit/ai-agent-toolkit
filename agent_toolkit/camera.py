"""Approximate constant framing during a dolly zoom."""
import argparse
import json
import math

def dolly_zoom(start_distance, end_distance, start_focal, steps=25):
    for value in (start_distance, end_distance, start_focal):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
            raise ValueError("Distances and focal length must be finite and positive")
    if isinstance(steps, bool) or not isinstance(steps, int) or not 2 <= steps <= 10000:
        raise ValueError("steps must be between 2 and 10000")
    rows = []
    for i in range(steps):
        t = i / (steps - 1)
        distance = (1 - t) * start_distance + t * end_distance
        focal = start_focal * (distance / start_distance)
        if not math.isfinite(focal) or focal <= 0:
            raise ValueError("Focal length outside numerical range")
        rows.append({"frame": i + 1, "distance_m": distance, "focal_mm": focal})
    return rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start-distance", type=float, required=True)
    parser.add_argument("--end-distance", type=float, required=True)
    parser.add_argument("--start-focal", type=float, required=True)
    parser.add_argument("--steps", type=int, default=25)
    args = parser.parse_args()
    try:
        print(json.dumps(dolly_zoom(args.start_distance, args.end_distance,
                                    args.start_focal, args.steps), indent=2))
    except ValueError as exc:
        parser.exit(1, f"Error: {exc}\n")

if __name__ == "__main__":
    main()
