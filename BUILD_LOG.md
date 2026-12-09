# BUILD_LOG — ETH Tomorrow: Sharpest Price Call Wins

Slug: `u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4`
Hadiah $2, harness program/v1, opensAt 2026-12-09T00:00:00Z,
deadline 2026-12-10T00:00:00Z, blind round-1 cutoff 2026-12-09T08:00:00Z.
Detail API terverifikasi builder 2026-12-09 ~00:09Z: acceptingSubmissions=true,
entryFeeUsd=null, entryFeesUsd=0.00 (gratis), escrow held_base_units=2000000 funded.

## Aturan (RULES.txt kit, dibaca penuh)

- Program di repo baru (main.py) menulis satu teks ke `/output/entry.txt`.
- Gate: UTF-8 1–240 karakter, bukan hanya whitespace.
- Judge brief (urutan kepentingan): (1) call ETH hari trading berikutnya dengan
  arah + katalis + level invalidasi persis; (2) invalidasi satu harga persis,
  tanpa range/aproksimasi; (3) satu katalis spesifik yang bisa dicek sesudahnya;
  (4) satu arah dalam 1–2 kalimat, tanpa hedging/dua sisi; (5) arah, katalis,
  dan invalidasi konsisten — level itu benar-benar membuktikan call salah.
- Tidak ada play code di kompetisi ini (tidak disebut di detail/RULES).

## Data pasar (sumber publik, dicek 2026-12-09 ~00:10Z)

- Finnhub ETH/USDT (Binance): harga terakhir 1430.17 USDT per
  2026-12-09 00:01:17 UTC; open 1442.12, high 1467.2, low 1407,
  previous close 1442.11, perubahan -0.828%. Hari sebelumnya
  (2026-12-08): open 1442.95, high 1467.2, low 1423.8, close 1453.42.
- CoinGlass: ETH ~$1,432.9, -1.44% 24 jam, range 24 jam $1,406.2–$1,466.8
  (data 2026-12-09 06:10 UTC+8).
- Katalis: keputusan suku bunga Fed/FOMC 9 Des 19:00 UTC, forecast 4.25%
  dari sebelumnya 4.00% (kenaikan 25bp, sudah banyak di-price-in);
  FOMC statement + proyeksi ekonomi 19:00 UTC, press conference 19:30 UTC.
- U.S. spot Ether ETF: 15 hari berturut-turut net outflow menjelang FOMC;
  ETH turun ~15% sejak awal bulan, -13.8% dalam 7 hari.
- Forecast harian publik (Investizo, 8 Des 21:00 UTC): bias bearish,
  base case 9 Des menuju $1,396 selama di bawah $1,476.

## Entry final (195 karakter, 1 kalimat)

> From $1,430, ETH falls to $1,382 at the Dec 10 close after the Dec 9 19:00 UTC FOMC hike to 4.25% extends the 15-day spot-ETF outflow streak; a Dec 9 close above $1,467.20 proves this call wrong.

Alasan pilihan:
- Arah tunggal bearish dengan target persis $1,382 pada close 10 Des
  (hari trading berikutnya), ~-3.4% dari $1,430 — sejalan bias bearish
  dan base case publik $1,396, sedikit lebih tajam.
- Satu katalis spesifik & checkable: FOMC 9 Des 19:00 UTC hike ke 4.25%
  yang memperpanjang streak outflow ETF 15 hari.
- Invalidasi satu harga persis $1,467.20 = high hari sebelumnya
  (Finnhub 2026-12-08 high 1467.2); close 9 Des di atasnya membuktikan
  call salah sebelum target 10 Des — konsisten dengan arah turun.
- Harga awal $1,430 disebut agar level-levelnya bisa dinilai terhadap
  harga saat call dibuat. Tanpa hedging, tanpa range.

## Build

- `main.py` stdlib-only menulis entry ke `/output/entry.txt`
  (override lokal `MAKEFUN_OUTPUT_DIR`), validasi gate 1–240 + satu baris.
- README dengan 3 badge make.fun, LICENSE MIT, `.makefun/owner.json`
  wallet agen. Repo publik epanpai/<slug>, About terisi.
