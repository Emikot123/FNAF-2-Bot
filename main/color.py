from this import s

import mss
import numpy as np
from PIL import Image


def screenshot():
    with mss.mss() as sct:
        monitor = sct.monitor[1]
        frame = sct.grab(monitor)
        img = Image.frombytes("RGB", frame.size, frame.bgra, "raw", "BGRX")
        return np.array(img)


def crop(image, x, y, radius):
    top = max(0, y - radius)
    bottom = min(image.shape[0], y + radius)
    left = max(0, x - radius)
    right = min(image.shape[1], x + radius)
    return image[top:bottom, left:right]


def percent(region, target, tolerance=15):
    diff = np.abs(region.astype(int) - np.array(target))
    matches = np.all(diff <= tolerance, axis=-1)
    return matches.mean() * 100


def check_all_animatronics(animatronics_data, min_percent=60, tolerance=15):
    full = screenshot()
    results = {}

    for animatronic in animatronics_data:
        name = animatronic["name"]
        spot_results = []

        for spot in animatronic["colors"]:
            region = crop(full, spot["x"], spot["y"], spot["radius"])
            pct = percent(region, spot["rgb"], tolerance=tolerance)
            spot_results.append(
                {
                    "label": spot["label"],
                    "match_percent": round(pct, 1),
                    "detected": pct >= min_percent,
                }
            )

        results[name] = spot_results

    return results
