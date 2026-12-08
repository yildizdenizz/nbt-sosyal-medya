# NBT AGRO Arazide – video şablonu (onaylı, 8 Aralık 2026)

Çıktı: 1080x1920, 30 fps, H.264 (crf 24, veryfast), AAC 192k.

Akış:
1. Giriş: `intro2.py` → `if/0000-0224.png` (7,5 sn, logo mavisi #134094). "BU BÖLÜMDE" kartındaki metni bölüme göre değiştir.
2. Giriş sesi: `isfx3.wav` (7 sn, tok nota akışı: alçak oktav melodi + bas + C-F-G-C akorlar).
3. Kapanış: `outro2.py` → `outro.png` (3 sn; iletişim + ürün ambalajları). Ses: `chime.wav`, son 3 sn.
4. Saha videosu: lanczos ile 1080x1920'ye, unsharp; ses loudnorm I=-16, 1 sn fade in/out, 6,5 sn gecikme.
5. Logo filigranı `wm.png` (sağ üst, %85 opaklık).
6. Ürün yerleşimi: `packov.py` → `ovL.png`, `ovR.png`; saha başlangıcından 1,2/1,5 sn sonra yandan kayarak girer, bitişten 2,2 sn önce çıkar.
7. xfade: giriş→saha 1,0 sn (offset 6,5), saha→kapanış 0,8 sn.

Not: amix + apad tek zincirde süreyi kısaltıyor; sesi iki adımda kur (saha+giriş, sonra pad + kapanış melodisi).
