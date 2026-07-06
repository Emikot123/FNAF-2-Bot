import color
import reaction
import simple_action as action


def loop():
    while True:
        action.abs_move(298, 608)
        image = color.screenshot()
        croping = color.crop(
            image,
        )
