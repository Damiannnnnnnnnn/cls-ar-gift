from pathlib import Path
from shutil import copyfile
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
SOURCE = ASSETS / "source"
FINAL = "--final" in sys.argv[1:]
OUTPUT = ROOT / ("poster_A3_final.png" if FINAL else "poster_A3_working.png")

# A3 portrait at 300 dpi.
W, H, DPI = 3508, 4961, 300
PAPER = (250, 250, 248)
INK = (24, 24, 24)
MID = (95, 95, 95)
LIGHT = (165, 165, 165)


def font(name: str, pt: float) -> ImageFont.FreeTypeFont:
    path = Path("C:/Windows/Fonts") / name
    return ImageFont.truetype(str(path), round(pt * DPI / 72))


def centered(draw: ImageDraw.ImageDraw, text: str, y: int, f: ImageFont.FreeTypeFont,
             fill=INK, spacing: int = 0) -> None:
    if spacing <= 0:
        draw.text((W // 2, y), text, font=f, fill=fill, anchor="mt")
        return
    widths = [draw.textlength(ch, font=f) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = (W - total) / 2
    for ch, cw in zip(text, widths):
        draw.text((round(x), y), ch, font=f, fill=fill, anchor="lt")
        x += cw + spacing


def draw_emblem(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int) -> None:
    draw.ellipse((cx-r, cy-r, cx+r, cy+r), outline=INK, width=8)
    # Three-point Mercedes star, drawn as a precise, simple vector mark.
    points = [(cx, cy-r+13), (cx-10, cy-7), (cx-r+12, cy+r-10),
              (cx-3, cy+7), (cx+r-12, cy+r-10), (cx+10, cy-7)]
    draw.polygon(points, fill=INK)
    draw.ellipse((cx-9, cy-9, cx+9, cy+9), fill=PAPER)


def main() -> None:
    supplied_final = SOURCE / "poster_A3_final_user.png"
    if FINAL and supplied_final.is_file():
        with Image.open(supplied_final) as supplied:
            if supplied.size != (W, H):
                raise ValueError(f"Posterul furnizat trebuie să aibă {W} x {H} px; are {supplied.size}.")
            copyfile(supplied_final, ROOT / "poster_A3_final.png")
            copyfile(supplied_final, ROOT / "poster_A3_preview.png")
            supplied.convert("RGB").save(ROOT / "poster_A3_final.pdf", "PDF", resolution=DPI)
        print(f"Poster final păstrat din fișierul furnizat: {supplied_final}")
        return

    cutout_path = ASSETS / "processed" / "masina_decupata.png"
    if not cutout_path.exists():
        raise FileNotFoundError(f"Lipsește decupajul fotografiei: {cutout_path}")

    page = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(page)

    # Subtle, restrained frame and rules echo the approved composition.
    pad = 150
    draw.rectangle((pad, pad, W-pad, H-pad), outline=(214, 214, 211), width=3)
    draw_emblem(draw, W//2, 360, 67)
    centered(draw, "MERCEDES-BENZ", 495, font("georgia.ttf", 22), spacing=9)
    draw.line((610, 558, 1000, 558), fill=LIGHT, width=3)
    draw.line((2508, 558, 2898, 558), fill=LIGHT, width=3)

    centered(draw, "CLS", 665, font("arialbi.ttf", 238), fill=(32, 32, 32))

    # A faint title tint sits behind the real car without changing the photograph.
    title = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    td = ImageDraw.Draw(title)
    tf = font("arialbi.ttf", 238)
    bbox = td.textbbox((0, 0), "CLS", font=tf)
    tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
    td.text(((W-tw)//2, 665-bbox[1]), "CLS", font=tf, fill=(28, 28, 28, 32))
    # Car is the primary image; it is kept at its generated cutout ratio.
    car = Image.open(cutout_path).convert("RGBA")
    alpha = car.getchannel("A")
    box = alpha.getbbox()
    if box:
        car = car.crop(box)
    car_width = 2470
    car_height = round(car.height * car_width / car.width)
    car = car.resize((car_width, car_height), Image.Resampling.LANCZOS)
    car_x = (W-car_width)//2
    car_y = 1135
    # Softly blend the subtle title behind the vehicle.
    page = Image.alpha_composite(page.convert("RGBA"), title)
    page.alpha_composite(car, (car_x, car_y))
    page = page.convert("RGB")
    draw = ImageDraw.Draw(page)

    # Small descriptive line; omit every unverified performance specification.
    desc = "The Mercedes-Benz CLS combines the elegance of a luxury sedan"
    desc2 = "with the dynamic character of a four-door coupé."
    centered(draw, desc, 3230, font("ariali.ttf", 17), fill=(58, 58, 58))
    centered(draw, desc2, 3310, font("ariali.ttf", 17), fill=(58, 58, 58))
    draw.line((320, 3700, W-320, 3700), fill=(190, 190, 187), width=3)

    # The footer carries only verified identity details; all performance
    # numbers from the mockup are omitted. The final QR is inserted after the
    # public URL is verified.
    footer = [
        ("BRAND", "MERCEDES-BENZ", 540),
        ("MODEL", "CLS", 1430),
        ("BODY STYLE", "FOUR-DOOR COUPÉ", 2320),
    ]
    for label, value, cx in footer:
        draw.text((cx, 3890), label, font=font("arialbd.ttf", 13), fill=MID, anchor="mt")
        draw.text((cx, 3970), value, font=font("arial.ttf", 17), fill=INK, anchor="mt")
    for cx in (985, 1875):
        draw.line((cx, 3880, cx, 4095), fill=(190, 190, 187), width=2)

    qr_path = ASSETS / "qr_final.png"
    if FINAL and not qr_path.exists():
        raise FileNotFoundError("Generează QR-ul doar după verificarea URL-ului public.")
    if FINAL:
        qr = Image.open(qr_path).convert("RGB")
        qr = qr.resize((290, 290), Image.Resampling.NEAREST)
        # The source QR already has its four-module quiet zone.
        page.paste(qr, (W-350, 3845))

    page.save(OUTPUT, dpi=(DPI, DPI), optimize=True)
    if FINAL:
        page.save(ROOT / "poster_A3_preview.png", dpi=(DPI, DPI), optimize=True)
        page.save(ROOT / "poster_A3_final.pdf", "PDF", resolution=DPI)


if __name__ == "__main__":
    main()
