"""Generate 3DAI icons (carbon + crimson). Usage: python tools/make_icons.py desktop|android"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

def font(size):
    for p in ("C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)

def icon(n=1024):
    im = Image.new("RGB", (n, n), (12, 12, 14))
    d = ImageDraw.Draw(im)
    for i in range(-n, n, 14):                      # carbon weave
        d.line([(i, 0), (i + n, n)], fill=(22, 22, 26), width=5)
        d.line([(i, n), (i + n, 0)], fill=(8, 8, 10), width=5)
    for k, c in enumerate([(120, 8, 20), (190, 16, 36), (255, 59, 78)]):   # crimson frame
        m = int(n * 0.035) + k * int(n * 0.012)
        d.rounded_rectangle([m, m, n - m, n - m], radius=int(n * 0.12), outline=c, width=int(n * 0.012))
    f = font(int(n * 0.36)); t1, t2 = "3D", "AI"
    w1 = d.textlength(t1, font=f); w2 = d.textlength(t2, font=f); x = (n - w1 - w2) / 2; y = n * 0.32
    d.text((x, y), t1, font=f, fill=(235, 235, 240)); d.text((x + w1, y), t2, font=f, fill=(255, 59, 78))
    return im

mode = sys.argv[1] if len(sys.argv) > 1 else "desktop"
im = icon()
if mode == "desktop":
    os.makedirs("apps/desktop_electron/build", exist_ok=True)
    im.save("apps/desktop_electron/build/icon.png")
    im.save("apps/desktop_electron/build/icon.ico", sizes=[(256, 256), (128, 128), (64, 64), (48, 48), (32, 32), (16, 16)])
else:
    base = "apps/android_app/android/app/src/main/res"
    sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
    for dens, px in sizes.items():
        d = os.path.join(base, "mipmap-" + dens)
        if not os.path.isdir(d):
            continue
        for nm in ("ic_launcher.png", "ic_launcher_round.png"):
            im.resize((px, px), Image.LANCZOS).save(os.path.join(d, nm))
        fg = Image.new("RGBA", (px * 108 // 48, px * 108 // 48), (0, 0, 0, 0))   # adaptive foreground
        inner = im.resize((px * 72 // 48, px * 72 // 48), Image.LANCZOS)
        fg.paste(inner, ((fg.width - inner.width) // 2, (fg.height - inner.height) // 2))
        fg.save(os.path.join(d, "ic_launcher_foreground.png"))
print("icons done:", mode)
