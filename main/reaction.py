import simple_action as action


def decide(name, data, info):
    if data[name]["detected"]:
        if info[name]["wear_mask"]:
            action.mask()
        elif info[name]["flashlight"]:
            ac
        else:
            pass
