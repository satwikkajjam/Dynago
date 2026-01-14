def get_scroll_direction(curr_y, prev_y):
    if prev_y is None:
        return None
    return "down" if curr_y > prev_y else "up"


def get_swipe_direction(curr_x, prev_x):
    if prev_x is None:
        return None
    return "right" if curr_x > prev_x else "left"
