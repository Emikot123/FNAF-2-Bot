import subprocess
from time import sleep
import mss
import numpy

def window_id():
    window = subprocess.run(
        ["xdotool", "search", "--name", "Five Nights"],
        capture_output=True,
        text=True
    )
    id = window.stdout.split()[0]
    return id


def screen_geometry(id: str):
    window = subprocess.run(
        ["xdotool", "getwindowgeometry", "--shell", id],
        capture_output = True,
        text = True
    )
    info = {}
    factors = window.stdout.strip().split("\n")

    for line in factors:
        key, value = line.split("=")
        info[key] = value

    width = int(info["WIDTH"])
    height = int(info["HEIGHT"])

    useful = {
        "width": width,
        "height": height
    }
    return useful


id = window_id()

geo = screen_geometry(id)

print(geo)