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

## Lisensi & kredit
MIT, lihat `LICENSE`. Style dan core engine berasal dari
[doorlessai/explainer-video](https://github.com/doorlessai/explainer-video)
(Crazy Mei); packaging plugin, driver render Python, dan aligner VO oleh Arfan Arfandi.

## Preview style
Preview hidup di `index.html` root repo (GitHub Pages: folder `/ (root)`);
file .skill tidak membawanya, jadi AI tidak ikut memuatnya.
Mode ringan: daftar teks saja, satu style dirender sebagai satu frame statis
pada detik pilihan (animasi mati), jadi tidak membebani HP.
