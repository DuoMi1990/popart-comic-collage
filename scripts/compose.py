#!/usr/bin/env python3
"""把原图上半区与波普漫画下半区按固定比例拼接，比例由代码保证。

用法:
    python3 compose.py <原图> <下半区漫画图> <输出图> [--top 0.30] [--focus 0.22]
"""
import argparse
from PIL import Image, ImageDraw


def compose(photo_path, comic_path, out_path, top_ratio=0.30, focus=0.22,
            width=1776, height=2368):
    split = int(height * top_ratio)

    src = Image.open(photo_path).convert("RGB")
    tw, th = src.size
    target = width / split
    if tw / th > target:
        ch = th
        cw = int(th * target)
        x0 = (tw - cw) // 2
        y0 = 0
    else:
        cw = tw
        ch = int(tw / target)
        x0 = 0
        y0 = max(0, int((th - ch) * focus))
    crop = src.crop((x0, y0, x0 + cw, y0 + ch)).resize((width, split), Image.LANCZOS)

    bot = Image.open(comic_path).convert("RGB")
    bot = bot.resize((width, width), Image.LANCZOS)
    bot = bot.resize((width, height - split), Image.LANCZOS)

    canvas = Image.new("RGB", (width, height), "white")
    canvas.paste(crop, (0, 0))
    canvas.paste(bot, (0, split))

    d = ImageDraw.Draw(canvas)
    d.rectangle([0, split - 3, width, split + 3], fill=(17, 17, 17))
    canvas.save(out_path)
    return out_path


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("photo")
    p.add_argument("comic")
    p.add_argument("out")
    p.add_argument("--top", type=float, default=0.30)
    p.add_argument("--focus", type=float, default=0.22)
    a = p.parse_args()
    print(compose(a.photo, a.comic, a.out, a.top, a.focus))
