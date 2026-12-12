from PIL import Image, ImageDraw, ImageFont

def load_font(size):
    # Try meme-style fonts, fall back to whatever works on your machine
    for name in ["impact.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"]:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()

def wrap_text(text, font, max_width, draw):
    words, lines, line = text.split(), [], ""
    for word in words:
        test = f"{line} {word}".strip()
        if draw.textlength(test, font=font) <= max_width:
            line = test
        else:
            lines.append(line)
            line = word
    lines.append(line)
    return lines

def add_caption(image, caption, position="bottom"):
    img = image.convert("RGB")
    draw = ImageDraw.Draw(img)
    font = load_font(max(20, img.width // 12))
    lines = wrap_text(caption.upper(), font, img.width * 0.9, draw)

    line_height = font.size + 6
    total = line_height * len(lines)
    y = 10 if position == "top" else img.height - total - 20

    for line in lines:
        w = draw.textlength(line, font=font)
        x = (img.width - w) / 2
        draw.text((x, y), line, font=font, fill="white",
                  stroke_width=max(2, font.size // 15), stroke_fill="black")
        y += line_height
    return img

