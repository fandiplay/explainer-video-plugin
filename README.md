# Explainer Video Plugin

Skill `/explainer-video` untuk Claude: 132 style animasi explainer (16:9 & 9:16),
render lewat engine WebGL bawaan (Three.js rev 170 di `engine/`), Playwright
Chromium, dan ffmpeg. Tanpa `node_modules`, tanpa `npm install`, tanpa TTS bawaan —
suara selalu voice-over dari pengguna.

## Cara pakai
1. Upload folder ini sebagai skill/plugin di Claude (160 file, di bawah batas 200).
2. Panggil `/explainer-video`, kasih style + format + cerita.
3. Claude membalas teks narasi siap copy ke TTS eksternal, lalu berhenti.
4. Kembali dengan file VO + teks narasi; Claude align timing, adaptasi style,
   tampilkan still preview, render MP4, dan laporkan bukti ffprobe.

Lihat `SKILL.md` untuk aturan main lengkap dan `styles/INDEX.md` untuk katalog.
