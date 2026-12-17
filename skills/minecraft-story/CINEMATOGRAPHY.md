# CINEMATOGRAPHY — bekal sutradara (prinsip, bukan aturan)

Dibaca sutradara sebelum S3 dan S5. Batas yang tidak boleh dilanggar ada di `RULES.md` HARD LIMITS; di sini hanya selera.

## Gerak
- **Gerak kamera punya motivasi**: subjek bergerak, kata baru jatuh, atau penonton harus menemukan sesuatu. Gerak
  tanpa alasan terbaca sebagai pengisi dan melemahkan gerak yang berarti. Kalau tidak ada alasan: `hold` atau `drift`.
- **Kecepatan mengikuti energi VO.** Kalimat cepat dan panik → push, whip, crash pendek. Kalimat pelan dan sedih →
  drift, rise, pull panjang. Kamera yang lebih tenang dari suaranya terasa mati; yang lebih ribut terasa murahan.
- **Cepat tapi halus**: ease in/out di setiap gerak, antisipasi kecil sebelum gerak besar, overshoot lalu menetap.
  Mata membaca gerak yang punya awal dan akhir; gerak linear terasa seperti mesin.
- **Gerak mulai di kata.** Push yang mulai tepat di kata kunci membuat kata itu terasa ditekan.
- **Kamera bebas**: tinggi dan sudut dipilih per beat (top-down untuk peta dan rencana, rendah untuk kuasa atau
  ancaman, tinggi untuk kecil dan sendirian). Tidak ada default setinggi mata.

## Ukuran, Fokus Tempat/Objek, dan Urutan
- **Fokus pada tempat & objek yang disebut narasi — bukan terkunci pada orangnya.** Kalau narasi menyebut *golem* lalu *hutan/pohon*, atau menyebut *peti / lentera / jembatan / tembok*, arahkan kamera ke **tempat atau objek tersebut** (`subject={"at": ...}` atau `sub_shots` pada `@word`), bukan diam di wajah narator!
- **Banyak objek sekaligus → wide / group shot (jangan kamera lompat-lompat liar).** Kalau banyak barang disebut bersamaan (*"ikan, kelapa, rumah"*), jangan buat kamera meloncat-loncat gila antar titik; pilih framing terbaik yang paling terbaca — misalnya **wide / group shot** (`wide`, `subject={"targets": [...]}`) yang menampilkan **semua objek sekaligus** (terutama bila kecil).
- **Larangan total mismatch narasi-ke-video (Gerbang 100/100 sebelum render):** Jika ada satu frame saja yang tidak lolos **100/100** cocok dengan narasi (objek hilang, prop tersembunyi, subjek salah), **JANGAN render** — perbaiki dan verifikasi `0 FAIL` lebih dulu.
- **Kontras ukuran antar shot.** Dua shot bersebelahan dengan ukuran, sudut, dan tinggi sama terasa seperti jump cut yang salah. Ganti minimal dua dari ketiganya.
- **Establishing sebelum detail.** Penonton harus tahu di mana mereka berada sebelum close-up; tanpa itu close-up
  tidak punya arti. Pengecualian yang disengaja: hook dibuka dengan detail misterius, lalu dibuka lebar.
- **Ritme per sekuens.** Sekuens yang memuncak makin rapat dan makin dekat; sekuens yang menjelaskan boleh lebih
  lebar dan lebih lama. Panjang shot mengikuti kalimat dan energinya, bukan angka detik.
- **Twist mendapat gambar terkuat**: sudut yang belum pernah dipakai, ditahan cukup lama untuk dibaca. Jangan potong
  tepat saat penonton baru mengerti.
- **Close-up wajah di momen emosi**; wajah harus jelas (tidak tertutup, tidak terpotong frame).

## Sambung
- **Potong saat ada aksi** (tangan bergerak, blok jatuh, kepala menoleh): gerak menyembunyikan potongan.
- **Kosakata transisi** (bukan daftar tertutup): HC = potong keras di kata (default untuk "But / Then / So"), SD =
  dissolve 6 f, XD = dissolve 12 f (waktu berlalu, mimpi, bayangan), match cut (bentuk atau gerak yang sama di dua
  tempat), whip ke potong (energi pindah tempat). Dissolve membuat aliran lembut; jangan dipakai di momen kejut.
- **Arah layar konsisten**: yang berjalan ke kanan tetap ke kanan sampai cerita membaliknya; arah pandang di
  shot A menunjuk ke subjek shot B.
- **Penutup menyambung ke hook** kalau cerita loop: kamera akhir = kamera awal, grade bertemu di frame 0.

## Komposisi 9:16
- **Kedalaman ditumpuk vertikal**: depan di bawah, tengah di tengah, belakang di atas. Frame sempit (lebar = tinggi ×
  0,5625), jadi kedalaman datang dari lapisan atas-bawah, bukan kiri-kanan.
- **Tiga lapisan**: foreground (atap, pagar, daun) membuat wide shot tidak terasa seperti peta kosong.
- **Subjek terbaca di layar HP**: wajah, prop, atau makhluk yang wajib terbaca butuh ukuran (`compose min`);
  kerumunan butuh jumlah (`count`). Frame yang dibuka ke tembok atau langit kosong tidak membawa cerita.
- **Zona aman Shorts** (HARD LIMITS 4): kanan dan bawah tertutup UI, caption di ±71 % tinggi.

## Gerak autokey: kapan cocok
| Gerak | Cocok untuk |
|---|---|
| hold / drift | dialog, membaca informasi, jeda emosi; drift = tetap hidup |
| push / pull | push = mendekat ke rahasia atau keputusan; pull = konsekuensi, sendirian |
| orbit / arc | memperlihatkan bentuk benda atau hubungan dua figur; arc = menutup ke subjek |
| pan / whip | pan = pindah perhatian pelan; whip = pindah cepat ke subjek berikut, sering diakhiri potong |
| tilt / rise / drop / crane | ukuran tinggi (menara, tembok), naik ke gambaran besar, turun ke detail |
| truck / track | ikut berjalan, paralaks lewat foreground |
| reveal | subjek mengecil ke dunianya: skala, akibat, akhir sekuens |
| zoom / crash / punch | zoom = perhatian; crash = kejut; punch = beat, lelucon, pukulan (mulai di kata) |
| dolly_zoom | ngeri, sadar tiba-tiba (sekali per video cukup) |
| handheld | tegang, sudut pandang tokoh |

Prinsip mana pun boleh dilanggar kalau beat-nya menuntut.

## Reference Visual Grammar (2026-12-17)
- **Scale is staged, not narrated:** tall rock/tower, huge foot, deep shaft/cavern, tiny crowd at edge — use wide/low/high shots and established set geometry; show size before naming it.
- **Repeated beats vary visually:** a montage (lava tries, failed climbs, calls at night) repeats the action with changed depth/lighting/angle/blocking; never reuse identical frames.
- **Quiet beats hold with body acting:** pickaxe hitting bedrock, lowered tool, sitting/looking down, walking away — 1.5–2.5s held shot with a visible action beats a statue.
- **Discovery/reversal gets the strongest new angle:** giant's sleeping face, parent landing beside kid, two-shot reveal — new angle + enough hold to read.
- **Vanilla faces:** emotion comes from distance, eyelines, head turns, posture, hands, props, particles and light — not painted overlays.
