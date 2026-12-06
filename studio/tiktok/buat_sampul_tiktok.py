#!/usr/bin/env python3
"""Membuat sampul ukuran TikTok dari thumbnail-9x16.png tiap folder video.
Keluaran per folder:
  sampul-tiktok-1080x1920.jpg   (unggah ini sebagai cover)
  sampul-tiktok-grid-1080x1440.jpg  (pratinjau tampilan grid profil 3:4, potongan tengah)
  sampul-tiktok-panduan.jpg  (pratinjau + garis zona aman, hanya untuk dicek)
Pemakaian: python3 buat_sampul_tiktok.py ../antrian/10-ribka [folder lain ...]
"""
import sys, os
from PIL import Image, ImageDraw
for d in sys.argv[1:]:
    src = Image.open(os.path.join(d, "thumbnail-9x16.png")).convert("RGB")
    assert src.size == (1080, 1920), src.size
    src.save(os.path.join(d, "sampul-tiktok-1080x1920.jpg"), quality=95)
    src.crop((0, 240, 1080, 1680)).save(os.path.join(d, "sampul-tiktok-grid-1080x1440.jpg"), quality=95)
    g = src.copy().convert("RGBA"); ov = Image.new("RGBA", g.size, (0, 0, 0, 0)); o = ImageDraw.Draw(ov)
    o.rectangle((0, 0, 1080, 240), fill=(0, 0, 0, 130)); o.rectangle((0, 1680, 1080, 1920), fill=(0, 0, 0, 130))
    o.rectangle((0, 240, 1079, 1679), outline=(255, 230, 0, 255), width=6)
    o.text((20, 250), "Area grid profil 3:4 (yang terlihat)", fill=(255, 230, 0, 255))
    o.text((20, 1700), "Dipotong di grid profil", fill=(255, 255, 255, 255))
    Image.alpha_composite(g, ov).convert("RGB").save(os.path.join(d, "sampul-tiktok-panduan.jpg"), quality=90)
    print("ok", d)
