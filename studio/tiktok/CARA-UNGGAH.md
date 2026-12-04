# Unggah otomatis ke TikTok @satukisah

Alur (semi-otomatis, Anda tetap menekan tombol kirim):
1. **Sekali saja:** hubungkan akun TikTok lewat tautan otorisasi dari Claude (`tiktok_connect`), setujui di TikTok, lalu Claude memeriksa status akun `active` (`tiktok_accounts`).
2. **Tiap video:** Claude menjalankan `python3 studio/tiktok/siapkan_unggah.py studio/antrian/NN-tokoh` (cek format dan siapkan judul serta caption), mengunggah `video-final.mp4` ke penyimpanan Higgsfield (TikTok hanya menerima URL dari domain terverifikasi), lalu membuka formulir publikasi lewat `tiktok_prepare_publish`.
3. **Anda memeriksa formulir** (privasi, izin komentar, label AI, musik) dan menekan kirim. Pilih `DIRECT_POST` untuk tayang langsung atau `UPLOAD_TO_DRAFT` untuk disimpan sebagai draf dan dijadwalkan di aplikasi TikTok.
4. Claude memantau hasilnya lewat `tiktok_publish_status`.

Batas TikTok untuk video: MP4/WebM/MOV, maks 1 GB, 3 sampai 600 detik, minimal 360 px, 23 sampai 60 fps. Semua video seri ini (H.264, 1080x1920, 30 fps, sekitar 40 MB) memenuhi.

Yang belum bisa: unggah terjadwal tanpa Anda sama sekali. Penjadwalan waktu tayang dilakukan Anda di TikTok (draf lalu jadwalkan) atau lewat fitur jadwal bawaan TikTok Studio.
