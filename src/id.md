=== privacy
# Kebijakan Privasi Kati

**Tanggal berlaku:** {DATE}
**Aplikasi:** Kati AI Photo Editor (Android, paket `com.kati.photo`)
**Penyedia:** Nakarin Kachatan (Lingora Lab), Thailand ("kami")
**Kontak:** {EMAIL}

Kati adalah aplikasi edit foto. Sebagian besar fitur berjalan sepenuhnya di ponsel Anda. Kebijakan ini menjelaskan data apa yang keluar dari ponsel Anda, untuk apa, dan cara menghapusnya.

## 1. Ringkasan
- **Edit di perangkat:** edit, alat kecantikan, look wajah, bentuk tubuh, hapus latar, pas foto, filter, dan kolase berjalan di ponsel Anda. Foto-foto ini **tidak dikirim ke server kami**.
- **Foto profil AI:** hanya saat Anda memakai **Foto profil AI**, satu foto yang Anda pilih dikirim ke server kami dan ke penyedia AI kami (OpenAI, atau fal sebagai cadangan saat OpenAI tidak tersedia atau sedang sibuk) untuk membuat hasilnya. Foto dihapus setelah diproses.
- **Tanpa akun:** kami tidak meminta nama, email, atau nomor telepon. Aplikasi memakai ID anonim yang dibuat saat dipasang.
- **Pembayaran:** semua pembayaran ditangani Google Play. Kami tidak pernah melihat data kartu Anda.
- **Statistik penggunaan:** hitungan anonim alat mana yang dipakai, untuk memperbaiki aplikasi. Anda bisa mematikannya di Pengaturan.
- **Laporan crash:** jika aplikasi crash, laporan teknis tanpa foto atau data pribadi membantu kami memperbaikinya. Mengikuti sakelar yang sama dengan statistik penggunaan.
- **Hapus kapan saja:** di **Saya → Pengaturan → Hapus data saya**.

## 2. Akses foto dan izin
- Kati memakai pemilih foto Android. Aplikasi hanya melihat **foto yang Anda pilih**, bukan seluruh galeri.
- **Kamera:** dipakai hanya saat Anda membuka kamera di Kati.
- **Menyimpan:** foto tersimpan di `Pictures/Kati`, dan PDF pas foto di `Documents/Kati`.
- Kati tidak meminta izin membaca semua foto atau file Anda.
- **Cadangan Android:** di versi saat ini (0.1.0), foto yang disimpan di dalam aplikasi (salinan kecil "sebelum", foto dari kamera Kati, dan mask potongan latar) dapat ikut dalam cadangan Android ke **Google Drive milik Anda sendiri**, jika pencadangan aktif di ponsel Anda. Foto itu tidak dikirim ke server kami. Versi berikutnya tidak akan menyertakannya. Anda bisa mematikan pencadangan di setelan ponsel.

## 3. Data yang kami proses
### 3.1 Foto untuk Foto profil AI
- **Yang kami kirim:** satu foto yang Anda pilih untuk sebuah gaya Foto profil AI.
- **Ke mana:** server kami di Google Cloud di Bangkok, Thailand, lalu ke OpenAI (penyedia gambar AI utama kami) untuk membuat hasilnya. Saat OpenAI tidak tersedia atau sedang sibuk, foto yang sama dikirim ke fal (fal.ai, penyedia cadangan kami yang menjalankan model gambar FLUX).
- **Berapa lama disimpan:** kami menghapus foto dan hasilnya dari server kami segera setelah diproses. Kami tidak memakai foto Anda untuk melatih model. OpenAI memproses gambar sesuai kebijakan data API-nya dan dapat menyimpan data API untuk waktu terbatas guna memantau penyalahgunaan sebelum menghapusnya. Jika fal dipakai, kami meminta fal untuk tidak menyimpan permintaan dan menghapus file hasil dalam 10 menit; fal memproses gambar sesuai [kebijakan privasinya](https://fal.ai/privacy) dan dapat menyimpan sebagian log layanan.
- **Melaporkan hasil:** jika Anda mengetuk "Laporkan hasil ini", kami hanya menerima gaya, alasan yang Anda pilih, dan nomor permintaan. Tidak pernah fotonya.
- **Dasar hukum (EEA/Inggris):** menjalankan layanan yang Anda minta.

### 3.2 ID aplikasi anonim dan foto AI
- Kami memakai Firebase Anonymous Authentication untuk membuat ID acak bagi pemasangan Anda.
- Server kami menyimpan ID ini bersama sisa foto AI dan daftar riwayat Foto profil AI Anda (nama gaya dan tanggal, bukan foto).
- Dengan begitu foto AI Anda tetap ada setelah aplikasi dibuka ulang. ID ini tidak terhubung dengan nama atau akun Google Anda.

### 3.3 Pembelian (Kati Premium)
- Pembelian diproses oleh Google Play.
- Untuk memberi foto AI Premium, server kami menerima token pembelian dan ID produk dari aplikasi lalu memeriksanya dengan Google Play.
- Kami menyimpan status langganan, paket, dan tanggal perpanjangan bersama ID anonim Anda.
- Kami tidak menerima data pembayaran Anda.
- **Paket foto AI:** pembelian sekali lewat Google Play (bukan langganan, tidak diperpanjang otomatis). Server kami menerima token pembelian dan ID produk, memeriksanya dengan Google Play, lalu menambahkan foto ke ID anonim Anda. Foto paket tidak kedaluwarsa. Agar Anda dapat memulihkan paket setelah menghapus aplikasi atau berganti ponsel, server kami juga menyimpan nomor pesanan Google Play setiap paket bersama ID anonim Anda.

### 3.4 Keaslian aplikasi dan pengaturan
- **Keaslian aplikasi:** kami memakai Firebase App Check untuk memastikan permintaan berasal dari aplikasi asli. Ini membantu mencegah penyalahgunaan foto AI.
- **Pengaturan jarak jauh:** kami memakai Firebase Remote Config untuk menyalakan atau mematikan fitur. Ini mengunduh pengaturan ke ponsel Anda dan tidak mengunggah data pribadi Anda.
- **Log server:** saat aplikasi menghubungi server kami, log mencatat alamat IP, waktu, dan detail teknis permintaan. Log disimpan tidak lebih dari 30 hari, lalu dihapus otomatis. Log tidak pernah berisi foto.

### 3.5 Catatan pencegahan penyalahgunaan
- Untuk mencegah penyalahgunaan Foto profil AI serta pemulihan paket atau pengembalian dana berulang, server kami menyimpan penghitung kecil yang terhubung dengan ID anonim Anda dan hasil pemeriksaan keaslian perangkat.
- Penghitung ini tetap disimpan meskipun Anda memakai "Hapus data saya". Tanpanya, seseorang bisa mereset aplikasi berulang kali untuk menghindari batasan ini.
- Penghitung ini tidak berisi foto atau data pribadi.

### 3.6 Statistik penggunaan (Firebase Analytics)
- **Yang kami kumpulkan:** peristiwa anonim seperti membuka aplikasi, membuka atau menerapkan alat (hanya namanya), menyimpan (jumlah alat yang dipakai), membuka halaman Premium atau lembar paket (dari layar mana), dan pembelian yang selesai.
- **Pembelian:** untuk pembelian yang selesai, Google Analytics otomatis mencatat ID produk, nama produk, harga, mata uang, dan jumlah, serta apakah itu langganan, uji coba gratis, atau harga perkenalan. Detail kartu atau pembayaran Anda tidak diterima.
- **Tidak pernah dikumpulkan:** foto Anda, teks yang Anda ketik, nama file, atau lokasi GPS. Tanpa ID iklan, tanpa Google Signals, dan tanpa ID pengguna yang terkait dengan Anda.
- **Perkiraan lokasi:** kami tidak mengumpulkan lokasi GPS. Google Analytics memperkirakan negara dan kota Anda secara kasar dari alamat IP. Mematikan sakelar statistik di bawah akan menghentikannya.
- **Alasannya:** untuk mengetahui alat mana yang dipakai dan bagian aplikasi mana yang perlu diperbaiki. Dasar hukum (EEA/Inggris): persetujuan Anda. Di tempat lain: kepentingan sah kami untuk memperbaiki aplikasi.
- **EEA, Inggris, dan Swiss:** tidak ada yang dikumpulkan kecuali Anda setuju di formulir persetujuan Google.
- **Mematikan:** **Saya → Pengaturan → Kirim statistik penggunaan anonim**. Pengiriman langsung berhenti. "Hapus data saya" juga mengatur ulang ID statistik.
- **Disimpan:** 2 bulan di Google Analytics, lalu dihapus.

### 3.7 Laporan crash (Firebase Crashlytics)
- **Yang kami kumpulkan:** saat aplikasi crash atau sebuah alat gagal: model ponsel, versi Android, versi aplikasi, letak masalah di kode aplikasi, dan hanya rincian berikut: alat yang sedang dibuka, ukuran foto dalam piksel (misalnya 4000×3000), total memori ponsel, dan apakah GPU atau CPU yang dipakai. Crashlytics juga menambahkan ID instalasi acak yang tidak terkait dengan nama atau akun Anda.
- **Tidak pernah dikumpulkan:** foto Anda, teks yang Anda ketik, nama file, lokasi penyimpanan file, atau lokasi Anda. Tanpa ID pengguna.
- **Alasannya:** untuk menemukan dan memperbaiki crash. Dasar hukum (EEA/Inggris): persetujuan Anda. Di tempat lain: kepentingan sah kami agar aplikasi berjalan dengan baik.
- **Sakelar yang sama dengan statistik penggunaan:** mematikan **Kirim statistik penggunaan anonim** juga menghentikan laporan crash dan menghapus laporan yang belum terkirim. Di EEA, Inggris, dan Swiss, tidak ada yang dikirim kecuali Anda setuju di formulir persetujuan Google.
- **Disimpan:** 90 hari di Firebase Crashlytics, lalu dihapus.

## 4. Yang tidak kami lakukan
- Kami tidak menjual data pribadi Anda.
- Kami tidak mengunggah galeri Anda atau foto apa pun yang tidak Anda pilih untuk Foto profil AI.
- Kami tidak memakai foto Anda untuk melatih model AI.
- Kami tidak memakai data wajah untuk mengenali Anda. Titik wajah yang dipakai alat kecantikan dihitung di ponsel Anda dan tidak disimpan atau dikirim.
- Kami tidak memakai ID iklan, dan Kati tidak menampilkan iklan.

## 5. Berbagi data
- **Penyedia layanan** yang membantu menjalankan aplikasi: Google (Firebase, Cloud Run, Google Play), OpenAI (pembuatan gambar Foto profil AI), dan fal (pembuatan gambar AI cadangan, saat OpenAI tidak tersedia atau sedang sibuk).
- **Laporan crash** diproses untuk kami oleh Google (Firebase Crashlytics).
- **Alasan hukum:** kami dapat membagikan data jika diwajibkan hukum.
- **Berbagi atas pilihan Anda:** saat Anda membagikan foto atau klip sebelum/sesudah ke aplikasi lain, seperti TikTok, Instagram, Facebook, atau X, kebijakan privasi aplikasi tersebut yang berlaku.

## 6. Transfer internasional
- Server kami berada di Thailand. Google, OpenAI, dan fal dapat memproses data di negara lain, termasuk Amerika Serikat.
- Bila diwajibkan, transfer ini dilindungi klausul kontrak standar dari penyedia tersebut.

## 7. Masa simpan
| Data | Berapa lama kami simpan |
|---|---|
| Foto dan hasil Foto profil AI | Dihapus segera setelah diproses di server kami |
| Daftar riwayat Foto profil AI | Sampai Anda menghapusnya atau memakai "Hapus data saya" |
| Foto AI Premium dan status langganan | Disimpan sampai Anda meminta kami menghapusnya; belum ada penghapusan otomatis. Foto AI Premium kembali saat Anda memulihkan pembelian |
| Paket foto AI: sisa foto dan nomor pesanan Google Play | Disimpan agar dapat dipulihkan, sampai Anda meminta kami menghapusnya; belum ada penghapusan otomatis |
| Laporan hasil (gaya, alasan, nomor permintaan) | Disimpan sampai Anda meminta kami menghapusnya; belum ada penghapusan otomatis |
| Penghitung pencegahan penyalahgunaan | Disimpan sampai Anda meminta kami menghapusnya; belum ada penghapusan otomatis |
| Log server (dengan alamat IP) | Tidak lebih dari 30 hari, lalu dihapus otomatis |
| Statistik penggunaan | 2 bulan (Google Analytics), lalu dihapus |
| Laporan crash | 90 hari (Firebase Crashlytics), lalu dihapus |
| Data di ponsel Anda | Sampai Anda menghapusnya atau mencopot aplikasi |

## 8. Pilihan dan hak Anda
- **Hapus:** di aplikasi, buka **Saya → Pengaturan → Hapus data saya**. Ini menghapus favorit, pengaturan, dan riwayat Foto profil AI di ponsel Anda dan di server kami, serta mereset ID statistik. Foto tersimpan, langganan Premium, sisa foto AI, dan nomor pesanan paket tetap ada. Lihat [Cara menghapus data Anda](delete.html).
- **Statistik penggunaan:** matikan di **Saya → Pengaturan → Kirim statistik penggunaan anonim**.
- **Laporan crash:** dimatikan dengan sakelar yang sama. "Hapus data saya" juga menghapus laporan crash yang belum terkirim.
- **Copot aplikasi:** mencopot aplikasi menghapus semua data aplikasi di ponsel Anda.
- **Hak Anda:** tergantung tempat tinggal Anda (misalnya GDPR di EEA/Inggris, UU PDP di Indonesia, PDPA di Thailand atau Malaysia, LGPD di Brasil, atau PDPD Vietnam), Anda mungkin berhak mengakses, memperbaiki, menghapus, menolak, atau membatasi pemrosesan data Anda, serta mengadu ke otoritas perlindungan data.
- Untuk memakai hak ini, kirim email ke {EMAIL} dengan subjek "Kati privacy".

## 9. Anak-anak
- Kati tidak ditujukan untuk anak di bawah 13 tahun, atau di bawah usia minimum di negara Anda.
- Kami tidak dengan sengaja mengumpulkan data anak. Jika Anda yakin seorang anak memakai Foto profil AI, hubungi kami dan kami akan menghapus data terkait.

## 10. Keamanan
- **Saat dikirim:** data dienkripsi dengan HTTPS.
- **Di server:** akses dibatasi, dan kunci disimpan di Google Secret Manager.
- Tidak ada cara yang 100% aman, tetapi kami menyimpan data seminimal mungkin.

## 11. Perubahan
Jika kebijakan ini berubah, kami akan memperbarui tanggal berlaku dan, untuk perubahan penting, memberi tahu Anda di aplikasi.

## 12. Kontak
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== terms
# Ketentuan Penggunaan Kati

**Tanggal berlaku:** {DATE}
**Penyedia:** Nakarin Kachatan (Lingora Lab), Thailand ("kami")
**Kontak:** {EMAIL}

Dengan mengunduh atau memakai Kati ("aplikasi"), Anda menyetujui Ketentuan ini. Jika tidak setuju, mohon jangan memakai aplikasi. [Kebijakan Privasi](privacy.html) kami menjelaskan cara kami menangani data.

## 1. Siapa yang boleh memakai Kati
- Anda harus berusia minimal 13 tahun, atau usia minimum di negara Anda.
- Jika berusia di bawah 18 tahun, Anda perlu izin orang tua atau wali untuk membeli Kati Premium.

## 2. Foto Anda
- **Anda tetap pemiliknya.** Anda memiliki foto yang Anda edit dan hasil yang Anda buat.
- **Yang boleh kami lakukan:** kami memakai foto Anda hanya untuk menjalankan fitur yang Anda minta. Sebagian besar pengeditan terjadi di ponsel Anda.
- **Foto profil AI:** saat memakai Foto profil AI, Anda memberi kami dan penyedia AI kami izin terbatas untuk memproses foto yang Anda pilih, hanya untuk membuat hasil Anda. Kami menghapusnya setelah itu, seperti dijelaskan di Kebijakan Privasi.
- **Tanggung jawab Anda:** Anda harus berhak memakai setiap foto yang Anda edit, termasuk memiliki persetujuan orang yang ada di foto.

## 3. Penggunaan yang diperbolehkan
Anda setuju untuk tidak memakai Kati untuk:
- mengedit atau membagikan foto orang lain dengan cara yang melecehkan, mempermalukan, atau menipu mereka, atau tanpa izin mereka bila persetujuan diperlukan;
- membuat konten seksual yang melibatkan siapa pun di bawah 18 tahun, atau konten seksual orang nyata tanpa persetujuannya;
- menyamar sebagai orang lain, membuat dokumen identitas palsu, atau melakukan penipuan. Alat pas foto hanya untuk membuat foto asli Anda sendiri untuk keperluan resmi;
- melanggar hukum atau hak cipta, merek dagang, atau privasi siapa pun;
- membongkar, menyalin, atau menjual ulang aplikasi, menyalahgunakan foto AI, atau mencoba mengakali pembelian atau pemeriksaan keamanan.

Kami dapat menangguhkan fitur AI untuk pemasangan yang melanggar aturan ini. Anda dapat melaporkan hasil AI dengan "Laporkan hasil ini".

## 4. Gambar hasil edit dan hasil AI
- Alat kecantikan, bentuk wajah, bentuk tubuh, dan AI mengubah penampilan orang. Hasilnya adalah editan kreatif, bukan gambaran kenyataan. Mohon bijak saat membagikannya.
- Hasil AI dibuat otomatis dan bisa mengandung kesalahan. Kami tidak menjamin hasil tertentu.
- **Pas foto:** kami mengikuti aturan ukuran yang dipublikasikan, tetapi setiap instansi memutuskan sendiri apa yang diterima. Mohon periksa persyaratan terbaru instansi tujuan Anda. Kami tidak bertanggung jawab jika foto ditolak.

## 5. Kati Premium dan foto AI
- **Langganan:** Kati Premium dijual lewat Google Play sebagai langganan yang diperpanjang otomatis (mingguan, bulanan, atau tahunan). Harga ditampilkan di aplikasi dan di Google Play sebelum Anda membeli.
- **Penagihan:** Google Play menagih akun Anda saat pembelian dikonfirmasi dan di awal setiap periode perpanjangan, kecuali Anda membatalkan paling lambat 24 jam sebelum periode berakhir.
- **Pembatalan:** Anda dapat membatalkan kapan saja di Google Play → Pembayaran & langganan. Premium tetap aktif sampai akhir periode yang sudah dibayar.
- **Pengembalian dana:** ditangani sesuai kebijakan pengembalian dana Google Play. Kami tidak dapat mengembalikan dana secara langsung.
- **Uji coba gratis:** jika ada uji coba gratis, uji coba berubah menjadi langganan berbayar saat berakhir kecuali Anda membatalkan sebelumnya.
- **Foto AI dan uji coba gratis:** uji coba gratis tidak termasuk foto AI. Foto AI dimulai pada periode berbayar pertama.
- **Foto AI:** Premium memberi foto AI untuk setiap periode tagihan (bulanan atau mingguan) seperti yang ditampilkan di aplikasi. Foto AI Premium yang tidak terpakai tidak terbawa ke periode berikutnya. Foto AI tidak bernilai uang dan tidak dapat dipindahkan ke orang lain atau dijual. Foto AI Premium kembali di pemasangan baru saat Anda memulihkan pembelian.
- **Paket foto AI:** paket adalah pembelian sekali lewat Google Play, bukan langganan, dan tidak diperpanjang. Google Play menampilkan harga sebelum Anda membeli. Foto paket tidak kedaluwarsa, tidak bernilai uang, dan tidak dapat dipindahkan ke orang lain. Jika Anda menghapus aplikasi atau berganti ponsel, Anda dapat memulihkan sisa foto paket dengan nomor pesanan Google Play di **Saya → Pengaturan → Pulihkan paket foto AI**. Paket harga anggota hanya untuk anggota Premium: jika dibeli tanpa Premium, paket tidak memberi foto dan dananya dikembalikan lewat Google Play. Pembayaran yang tertunda memberi foto setelah Google Play mengonfirmasinya.
- **Perubahan:** kami dapat mengubah fitur atau harga Premium di masa depan. Perubahan harga akan mengikuti aturan Google Play dalam memberi tahu pelanggan.

## 6. Versi gratis
- Versi gratis dapat menambahkan logo Kati pada foto yang disimpan.
- Beberapa alat memungkinkan Anda mencoba fitur Premium sebelum menyimpan. Menyimpannya memerlukan Premium.

## 7. Aplikasi kami
- Kati, desain, logo, dan maskotnya (Mochi) adalah milik kami.
- Kami memberi Anda lisensi pribadi, non-eksklusif, dan tidak dapat dipindahkan untuk memakai aplikasi bagi keperluan pribadi non-komersial, ditambah penggunaan komersial atas foto hasil edit Anda sendiri, seperti foto produk untuk toko Anda.
- Kati memuat komponen sumber terbuka dengan lisensinya masing-masing, tercantum di Pengaturan → Lisensi sumber terbuka.

## 8. Layanan pihak ketiga
- Kati memakai layanan dari Google (Google Play, Firebase), OpenAI, dan fal.
- Saat Anda membagikan ke aplikasi seperti TikTok, Instagram, Facebook, atau X, ketentuan aplikasi tersebut yang berlaku. Kami tidak bertanggung jawab atas layanan itu.

## 9. Penafian
Kati disediakan "sebagaimana adanya" dan "sebagaimana tersedia". Sejauh diizinkan hukum, kami tidak menjamin aplikasi bebas kesalahan, selalu tersedia, atau cocok untuk tujuan tertentu.

## 10. Batasan tanggung jawab
- Sejauh diizinkan hukum, kami tidak bertanggung jawab atas kerugian tidak langsung atau konsekuensial, atau atas hilangnya data atau foto. Mohon cadangkan foto yang penting bagi Anda.
- Total tanggung jawab kami kepada Anda dibatasi pada jumlah yang Anda bayar untuk Kati Premium dan paket foto AI dalam 12 bulan sebelum klaim.
- Tidak ada dalam Ketentuan ini yang membatasi hak Anda menurut hukum perlindungan konsumen yang tidak dapat dikesampingkan.

## 11. Berhenti memakai
- Anda dapat berhenti memakai Kati kapan saja dengan mencopotnya. Jangan lupa membatalkan langganan di Google Play.
- Kami dapat berhenti menyediakan aplikasi atau sebagian fitur. Jika kami menghentikan fitur berbayar, kami akan berusaha memberi pemberitahuan yang wajar.

## 12. Perubahan Ketentuan
- Kami dapat memperbarui Ketentuan ini. Kami akan mengubah tanggal berlaku dan, untuk perubahan penting, memberi tahu Anda di aplikasi.
- Jika Anda tetap memakai Kati setelah perubahan berlaku, Anda menerima Ketentuan baru.

## 13. Hukum yang berlaku
- Ketentuan ini diatur oleh hukum Thailand.
- Jika Anda konsumen yang tinggal di negara lain, Anda tetap mendapat perlindungan hukum setempat.

## 14. Kontak
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== delete
# Cara menghapus data Kati Anda

**Aplikasi:** Kati AI Photo Editor (paket `com.kati.photo`) · **Penyedia:** Nakarin Kachatan (Lingora Lab)

## Hapus di aplikasi
1. Buka Kati dan ketuk **Saya** di bagian bawah.
2. Ketuk **Pengaturan** (ikon roda gigi).
3. Gulir ke bawah dan ketuk **Hapus data saya**.
4. Baca daftarnya lalu ketuk **Hapus data**. Perlu koneksi internet.

## Yang dihapus
- Favorit (filter, look, resep) dan semua pengaturan di ponsel Anda.
- Riwayat Foto profil AI Anda, di ponsel dan di server kami.
- ID statistik penggunaan anonim (dibuat ID baru).
- Laporan crash di ponsel Anda yang belum terkirim.

## Yang tetap ada
- Foto yang Anda simpan di ponsel (hapus lewat galeri).
- Langganan Premium Anda (kelola atau batalkan di Google Play → Pembayaran & langganan).
- Sisa foto AI, paket foto AI beserta nomor pesanan Google Play-nya (agar dapat dipulihkan), dan penghitung kecil pencegahan penyalahgunaan tanpa foto atau data pribadi (disimpan sampai Anda meminta kami menghapusnya; belum ada penghapusan otomatis).
- Log server dengan alamat IP Anda (dihapus otomatis dalam 30 hari).
- Di versi saat ini (0.1.0), salinan foto di dalam aplikasi yang mungkin dicadangkan Android ke Google Drive milik Anda sendiri. Anda bisa menghapusnya di setelan cadangan Google Drive.

Foto yang dipakai untuk Foto profil AI tidak pernah disimpan: foto dihapus dari server kami segera setelah gambar selesai dibuat.

## Tanpa aplikasi
Jika Anda tidak lagi memiliki aplikasi, kirim email ke **{EMAIL}** dengan subjek "Kati delete my data". Kami membalas dalam 30 hari. Mencopot aplikasi menghapus semua data aplikasi di ponsel Anda.

[Kebijakan Privasi](privacy.html) · [Ketentuan Penggunaan](terms.html)
