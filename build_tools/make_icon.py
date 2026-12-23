from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "resources"
BASE_SIZE = 1024
SUPERSAMPLE = 4


def scaled(value):
    return int(round(value * SUPERSAMPLE))


def box(left, top, right, bottom):
    return (scaled(left), scaled(top), scaled(right), scaled(bottom))


def make_icon():
    size = BASE_SIZE * SUPERSAMPLE
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(icon)

    # Rounded cabinet with a restrained Mega Drive red accent.
    draw.rounded_rectangle(
        box(54, 54, 970, 970),
        radius=scaled(205),
        fill=(20, 20, 29, 255),
        outline=(226, 76, 76, 255),
        width=scaled(20),
    )
    draw.rounded_rectangle(
        box(78, 78, 946, 946),
        radius=scaled(184),
        outline=(47, 47, 61, 255),
        width=scaled(8),
    )

    # Controller silhouette from the body and two grips.
    pad_color = (242, 232, 213, 255)
    draw.rounded_rectangle(box(205, 425, 819, 690), radius=scaled(92), fill=pad_color)
    draw.ellipse(box(112, 520, 382, 908), fill=pad_color)
    draw.ellipse(box(642, 520, 912, 908), fill=pad_color)

    # Dark D-pad on the left.
    dpad_color = (28, 28, 38, 255)
    draw.rounded_rectangle(box(326, 469, 394, 671), radius=scaled(28), fill=dpad_color)
    draw.rounded_rectangle(box(263, 532, 457, 600), radius=scaled(28), fill=dpad_color)

    # Warm red face buttons on the right.
    button_color = (226, 76, 76, 255)
    button_highlight = (255, 149, 142, 255)
    for cx, cy in ((605, 570), (755, 570), (680, 495), (680, 645)):
        draw.ellipse(box(cx - 38, cy - 38, cx + 38, cy + 38), fill=button_color)
        draw.ellipse(box(cx - 19, cy - 24, cx - 5, cy - 10), fill=button_highlight)

    # A small red power light keeps the center readable at medium sizes.
    draw.ellipse(box(480, 530, 534, 584), fill=(226, 76, 76, 255))
    draw.ellipse(box(493, 543, 521, 571), fill=(255, 179, 174, 255))

    icon = icon.resize((BASE_SIZE, BASE_SIZE), Image.Resampling.LANCZOS)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    icon.save(OUT_DIR / "MesenMD.png")
    icon.save(
        OUT_DIR / "MesenMD.ico",
        format="ICO",
        sizes=[(16, 16), (20, 20), (24, 24), (32, 32), (40, 40),
               (48, 48), (64, 64), (128, 128), (256, 256)],
    )


if __name__ == "__main__":
    make_icon()
