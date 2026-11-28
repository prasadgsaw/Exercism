def label(colors):
    color_list = ['black', 'brown', 'red', 'orange', 'yellow', 'green', 'blue', 'violet', 'grey', 'white']
    resistance = (color_list.index(colors[0]) * 10 + color_list.index(colors[1])) * (10 ** color_list.index(colors[2]))
    if resistance >= 1000000000:
        return f"{resistance / 1000000000:.0f} gigaohms"
    elif resistance >= 1000000:
        return f"{resistance / 1000000:.0f} megaohms"
    elif resistance >= 1000:
        return f"{resistance / 1000:.0f} kiloohms"
    else:
        return f"{resistance:.0f} ohms"