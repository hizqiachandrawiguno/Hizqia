#!/usr/bin/env python3
"""Menyiapkan paket unggah TikTok untuk satu video dari studio/antrian/NN-tokoh/.

Pemakaian:  python3 siapkan_unggah.py ../antrian/10-ribka
Keluaran: periksa berkas video (format, durasi, fps, ukuran) terhadap batas TikTok, lalu mencetak
  - judul singkat (maks 150 karakter, hook + tagar utama) untuk kolom title
  - caption lengkap (dari unggah.md) untuk kolom description
Pengunggahan sebenarnya dilakukan lewat alat TikTok di Claude (lihat CARA-UNGGAH.md); pengguna yang menekan tombol kirim.
"""
import sys, re, json, subprocess, os

def probe(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
        "stream=width,height,r_frame_rate,codec_name:format=duration,size", "-of", "json", path])
    d = json.loads(out); s = d["streams"][0]; f = d["format"]
    n, m = s["r_frame_rate"].split("/")
    return dict(w=s["width"], h=s["height"], fps=float(n) / float(m), codec=s["codec_name"], dur=float(f["duration"]), mb=int(f["size"]) / 1e6)

def caption(folder):
    t = open(os.path.join(folder, "unggah.md"), encoding="utf-8").read()
    m = re.search(r"## Caption TikTok\s*```\n(.*?)```", t, re.S)
    if not m: raise SystemExit("Caption TikTok tidak ditemukan di unggah.md")
    full = m.group(1).strip()
    lines = full.split("\n")
    tags = re.findall(r"#\w+", full)
    title = lines[0]
    for tg in tags[:6]:
        if len(title) + 1 + len(tg) <= 150: title += " " + tg
    return title[:150], full

def main():
    folder = sys.argv[1]
    video = os.path.join(folder, "video-final.mp4")
    p = probe(video)
    problems = []
    if p["codec"] != "h264": problems.append("kodek bukan h264")
    if min(p["w"], p["h"]) < 360: problems.append("sisi terpendek di bawah 360 px")
    if not (3 <= p["dur"] <= 600): problems.append("durasi di luar 3-600 detik")
    if not (23 <= p["fps"] <= 60): problems.append("fps di luar 23-60")
    if p["mb"] > 1000: problems.append("ukuran di atas 1 GB")
    print("VIDEO:", video); print("  %dx%d, %.1f dtk, %.1f fps, %.1f MB" % (p["w"], p["h"], p["dur"], p["fps"], p["mb"]))
    print("  OK untuk TikTok" if not problems else "  MASALAH: " + "; ".join(problems))
    title, full = caption(folder)
    print("\nTITLE (%d karakter):\n%s\n\nDESCRIPTION:\n%s" % (len(title), title, full))
    print("\nPengingat: aktifkan label konten buatan AI (is_aigc = true).")

if __name__ == "__main__":
    main()
