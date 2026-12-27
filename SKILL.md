---
name: explainer-video
description: Membuat video explainer MP4 (16:9 atau 9:16) dari 132 style animasi siap pakai, mengikuti narasi + voice-over pengguna. Render lewat engine WebGL bawaan skill, Playwright Chromium, dan ffmpeg. Tanpa node_modules, npm install, Remotion, dan tanpa TTS bawaan. Gunakan saat pengguna menyebut explainer-video, meminta video dari narasi/VO, atau memanggil /explainer-video.
---

# Explainer Video — 132 Style

Alur render: **Claude -> engine WebGL (`engine/three.module.js` + `core/runtime/` + `styles/`)
-> Playwright Chromium -> ffmpeg -> MP4.**
Tidak ada `node_modules`, `npm install`, Remotion, atau TTS bawaan.
Suara selalu VO dari pengguna (TTS eksternal mereka). Jangan membuat suara sendiri.

## Aturan main (jangan dilompati)
1. Pengguna memberi brief (style, cerita, format) ATAU langsung narasi + VO.
   - Brief saja: balas **teks narasi final** satu blok polos siap copy ke TTS
     eksternal (tanpa nomor/label di dalam blok) + estimasi durasi
     (±2,5 kata/detik) + storyboard singkat di luar blok. Lalu BERHENTI.
   - Narasi + VO langsung: lewati tahap narasi, lanjut ke langkah 3.
2. Pengguna kembali menempel teks narasi + melampirkan VO (WAV/MP3).
   Teks tempelan + VO adalah kebenaran; laporkan bila beda dari naskah awal.
   Jangan memotong/mempercepat/mengganti VO.
3. Alignment: `python3 scripts/align_vo.py inputs/voice.mp3 inputs/narasi.txt -o timing.json`
   (offline, stdlib + ffmpeg). Batas `estimated` wajib dilaporkan sebagai
   estimasi. VO senyap ditolak — minta file ulang.
4. Pilih style dari `styles/INDEX.md` (132 style, file-nya `styles/<nama>.html`), baca `styles/<style>.html` (demo itu sekaligus referensi style-nya). Salin demo itu jadi `scene.html` di
   root skill dan ubah path `../core/`/`../engine/` jadi `core/`/`engine/`, lalu adaptasi: durasi = durasi VO + ekor 1 detik, caption
   persis baris narasi dengan timing dari timing.json, satu baris = satu beat
   visual. Visual deterministik dari t (seekTo), tanpa Math.random/Date.now.
5. Preview dulu:
   `python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.mp3 --aspect 16:9 --stills 0.8,5,10`
   Tampilkan still awal/tengah/akhir; tunggu persetujuan kecuali pengguna bilang langsung gas.
6. Render penuh:
   `python3 scripts/render.py scene.html hasil.mp4 --voice inputs/voice.mp3 --aspect 16:9`
7. Verifikasi dan laporkan dengan bukti: ffprobe (codec, resolusi, fps,
   durasi), volume audio tidak senyap, still tidak blank, caption tidak
   terpotong. Jangan mengaku berhasil tanpa MP4 terverifikasi.

## Lingkungan
Butuh: python3, playwright (Python) + Chromium, ffmpeg.
Tidak butuh: internet, npm, pip, node_modules, numpy, Pillow.
Engine WebGL dan semua style sudah di dalam skill ini.
Bila playwright/Chromium tidak ada di sandbox, katakan terus terang dan
kirim scene.html + langkah render lokalnya. Jangan mengarang MP4.
