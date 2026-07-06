import subprocess
from operator import sub
from time import sleep

import mss
import numpy


def window_id():
    window = subprocess.run(
        ["xdotool", "search", "--name", "Five Nights"], capture_output=True, text=True
    )
    id = window.stdout.split()[0]
    return id


def screen_geometry(id: str):
    window = subprocess.run(
        ["xdotool", "getwindowgeometry", "--shell", id], capture_output=True, text=True
    )
    info = {}
    factors = window.stdout.strip().split("\n")

    for line in factors:
        key, value = line.split("=")
        info[key] = value

    width = int(info["WIDTH"])
    height = int(info["HEIGHT"])

    useful = {"width": width, "height": height}
    return useful


def screenshot():
    with mss.mss() as sct:
        monitor = sct.monitor[1]
        frame = sct.grab(monitor)
        return frame


def abs_move(x: int, y: int):
    subprocess.run(["ydotool", "mousemove", "-a", "--", str(x), str(y)])


def rel_move(x: int, y: int):
    subprocess.run(["ydotool", "mousemove", "--", str(x), str(y)])


def smooth_move(start, end, duration, steps):
    abs_move(start[0], start[1])
    time_per_step = duration / steps

    dis_x = end[0] - start[0]
    dis_y = end[1] - start[1]

    prev_x, prev_y = 0, 0

    for i in range(1, steps + 1):
        target_x = int(dis_x * i / steps)
        target_y = int(dis_y * i / steps)

        rel_move(target_x - prev_x, target_y - prev_y)

        prev_x, prev_y = target_x, target_y
        sleep(time_per_step)


def mask():
    abs_move(400, 1000)
    sleep(0.05)
    abs_move(960, 540)
    sleep(5.5)
    smooth_move([552, 455], [275, 1040], 0.5, 100)
    abs_move(400, 400)


def camera_first(time):
    abs_move(960, 540)
    sleep(0.03)
    smooth_move([960, 540], [1375, 1019], 0.3, 100)
    sleep(1)
    abs_move(1784, 656)
    subprocess.run(["xdotool", "click", "1"])
    sleep(1)
    abs_move(811, 842)
    subprocess.run(["xdotool", "mousedown", "1"])
    sleep(time)
    subprocess.run(["xdotool", "mouseup", "1"])
    smooth_move([811, 842], [1154, 1023], 0.3, 100)


def camera(time):
    abs_move(960, 540)
    sleep(0.03)
    smooth_move([960, 540], [1375, 1019], 0.3, 100)
    sleep(1)
    abs_move(811, 842)
    subprocess.run(["xdotool", "mousedown", "1"])
    sleep(time)
    subprocess.run(["xdotool", "mouseup", "1"])
    smooth_move([811, 842], [1154, 1023], 0.3, 100)
