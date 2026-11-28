# kantor-kiki-pemicu

Repo publik kecil yang mengecek tiap ±5 menit apakah ada perintah Telegram untuk Kantor KikiAI
saat Mac/PC mati, lalu menyalakan workflow di repo privat. Menit GitHub Actions di repo publik gratis.

Tidak berisi rahasia: token disimpan di **Settings → Secrets** dan tidak pernah ditampilkan di log.
Isi pesan Telegram tidak dibaca di sini.

Secrets: `TELEGRAM_BOT_TOKEN`, `PEMICU_PAT` (fine-grained, hanya repo `kantor-kiki`, izin **Actions: Read and write**).
