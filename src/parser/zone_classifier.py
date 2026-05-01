def classify_blocks(blocks, page_width, page_height):
    zones = {
        "top": [],
        "left": [],
        "right": [],
        "bottom": []
    }

    for b in blocks:
        x0, y0, x1, y1, text, block_no = b[:6]
        text = text.strip()

        if not text:
            continue

        # Normalize coordinates
        x_ratio = x0 / page_width
        y_ratio = y0 / page_height

        if y_ratio < 0.2:
            zones["top"].append(text)

        elif x_ratio < 0.5:
            zones["left"].append(text)

        else:
            zones["right"].append(text)

    return zones