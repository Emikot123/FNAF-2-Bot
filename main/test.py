import subprocess
from time import sleep

import mss
import numpy
from simple_action import abs_move, camera, camera_first, mask, rel_move, smooth_move

sleep(10)
mask()
sleep(3)
abs_move(800, 500)
camera_first(3)
sleep(2)
camera(3)
