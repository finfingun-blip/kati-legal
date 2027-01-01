=== privacy
# Dasar Privasi Kati

**Tarikh berkuat kuasa:** {DATE}
**Aplikasi:** Kati AI Photo Editor (Android, pakej `com.kati.photo`)
**Penyedia:** Nakarin Kachatan (Lingora Lab), Thailand ("kami")
**Hubungi:** {EMAIL}

Kati ialah aplikasi suntingan foto. Kebanyakan ciri berjalan sepenuhnya pada telefon anda. Dasar ini menerangkan data yang keluar dari telefon anda, sebabnya, dan cara anda memadamnya.

## 1. Ringkasan
- **Suntingan pada peranti:** suntingan, alat kecantikan, gaya wajah, bentuk badan, buang latar, foto pasport, penapis dan kolaj berjalan pada telefon anda. Foto ini **tidak dihantar ke pelayan kami**.
- **Foto profil AI:** hanya apabila anda menggunakan **Foto profil AI**, satu foto yang anda pilih dihantar ke pelayan kami dan penyedia AI kami (OpenAI, atau fal sebagai sandaran apabila OpenAI tidak tersedia atau sibuk) untuk menghasilkan keputusan. Foto dipadam selepas diproses.
- **Tiada akaun:** kami tidak meminta nama, e-mel atau nombor telefon. Aplikasi menggunakan ID tanpa nama yang dicipta semasa pemasangan.
- **Pembayaran:** Google Play mengendalikan semua pembayaran. Kami tidak pernah melihat butiran kad anda.
- **Statistik penggunaan:** kiraan tanpa nama tentang alat yang digunakan, untuk menambah baik aplikasi. Anda boleh mematikannya dalam Tetapan.
- **Laporan ranap:** jika aplikasi ranap, laporan teknikal tanpa foto atau maklumat peribadi membantu kami membaikinya. Ia mengikut suis yang sama dengan statistik penggunaan.
- **Padam bila-bila masa:** di **Saya → Tetapan → Padam data saya**.

## 2. Akses foto dan kebenaran
- Kati menggunakan pemilih foto Android. Aplikasi hanya melihat **foto yang anda pilih**, bukan seluruh galeri.
- **Kamera:** digunakan hanya apabila anda membuka kamera dalam Kati.
- **Menyimpan:** foto yang disimpan masuk ke `Pictures/Kati`, dan PDF foto pasport masuk ke `Documents/Kati`.
- Kati tidak meminta kebenaran untuk membaca semua foto atau fail anda.
- **Sandaran Android:** dalam versi semasa (0.1.0), foto yang disimpan di dalam aplikasi (salinan kecil "sebelum", foto daripada kamera Kati dan topeng potongan latar) mungkin disertakan dalam sandaran Android ke **Google Drive anda sendiri**, jika sandaran dihidupkan pada telefon anda. Foto itu tidak dihantar ke pelayan kami. Versi seterusnya tidak akan menyertakannya. Anda boleh mematikan sandaran dalam tetapan telefon.

## 3. Data yang kami proses
### 3.1 Foto untuk Foto profil AI
- **Apa yang dihantar:** satu foto yang anda pilih untuk sesuatu gaya Foto profil AI.
- **Ke mana:** pelayan kami di Google Cloud di Bangkok, Thailand, kemudian ke OpenAI (penyedia imej AI utama kami) untuk menghasilkan keputusan. Apabila OpenAI tidak tersedia atau sibuk, foto yang sama dihantar ke fal (fal.ai, penyedia sandaran kami yang menjalankan model imej FLUX).
- **Berapa lama disimpan:** kami memadam foto dan keputusan dari pelayan kami sejurus selepas diproses. Kami tidak menggunakan foto anda untuk melatih model. OpenAI memproses imej di bawah dasar data API mereka dan mungkin menyimpan data API untuk tempoh terhad bagi memantau penyalahgunaan sebelum memadamnya. Jika fal digunakan, kami meminta fal supaya tidak menyimpan permintaan dan memadam fail keputusan dalam masa 10 minit; fal memproses imej di bawah [dasar privasinya](https://fal.ai/privacy) dan mungkin menyimpan sebahagian log perkhidmatan.
- **Melaporkan keputusan:** jika anda mengetik "Laporkan hasil ini", kami hanya menerima gaya, sebab yang anda pilih dan nombor permintaan. Tidak sekali-kali foto.
- **Asas undang-undang (EEA/UK):** melaksanakan perkhidmatan yang anda minta.

### 3.2 ID aplikasi tanpa nama dan foto AI
- Kami menggunakan Firebase Anonymous Authentication untuk mencipta ID rawak bagi pemasangan anda.
- Pelayan kami menyimpan ID ini bersama baki foto AI dan senarai sejarah Foto profil AI anda (nama gaya dan tarikh, bukan foto).
- Ini membolehkan foto AI anda kekal selepas aplikasi dibuka semula. ID ini tidak dikaitkan dengan nama atau akaun Google anda.

### 3.3 Pembelian (Kati Premium)
- Google Play memproses pembelian.
- Untuk memberi foto AI Premium, pelayan kami menerima token pembelian dan ID produk daripada aplikasi dan menyemaknya dengan Google Play.
- Kami menyimpan status langganan, pelan dan tarikh pembaharuan bersama ID tanpa nama anda.
- Kami tidak menerima butiran pembayaran anda.
- **Pek foto AI:** pembelian sekali melalui Google Play (bukan langganan, tiada pembaharuan automatik). Pelayan kami menerima token pembelian dan ID produk, menyemaknya dengan Google Play dan menambah foto pada ID tanpa nama anda. Foto pek tidak luput. Supaya anda boleh memulihkan pek selepas memadam aplikasi atau menukar telefon, pelayan kami juga menyimpan nombor pesanan Google Play bagi setiap pek bersama ID tanpa nama anda.

### 3.4 Integriti aplikasi dan tetapan
- **Integriti aplikasi:** kami menggunakan Firebase App Check untuk mengesahkan permintaan datang daripada aplikasi sebenar. Ini membantu mencegah penyalahgunaan foto AI.
- **Tetapan jauh:** kami menggunakan Firebase Remote Config untuk menghidupkan atau mematikan ciri. Ini memuat turun tetapan ke telefon anda dan tidak memuat naik data peribadi anda.
- **Log pelayan:** apabila aplikasi menghubungi pelayan kami, log merekodkan alamat IP, masa dan butiran teknikal permintaan. Log disimpan tidak lebih daripada 30 hari, kemudian dipadam secara automatik. Log tidak sekali-kali mengandungi foto.

### 3.5 Rekod pencegahan penyalahgunaan
- Untuk mencegah penyalahgunaan Foto profil AI dan pemulihan pek atau bayaran balik berulang kali, pelayan kami menyimpan pembilang kecil yang dikaitkan dengan ID tanpa nama anda dan semakan integriti peranti.
- Pembilang ini kekal walaupun anda menggunakan "Padam data saya". Tanpanya, seseorang boleh menetapkan semula aplikasi berulang kali untuk mengelak had ini.
- Pembilang ini tidak mengandungi foto atau butiran peribadi.

### 3.6 Statistik penggunaan (Firebase Analytics)
- **Yang kami kumpul:** peristiwa tanpa nama seperti membuka aplikasi, membuka atau menggunakan alat (namanya sahaja), menyimpan (bilangan alat yang digunakan), membuka halaman Premium atau helaian pek (dari skrin mana) dan pembelian yang selesai.
- **Pembelian:** bagi pembelian yang selesai, Google Analytics merekodkan secara automatik ID produk, nama produk, harga, mata wang dan kuantiti, serta sama ada ia langganan, percubaan percuma atau harga pengenalan. Butiran kad atau pembayaran anda tidak diterima.
- **Tidak sekali-kali dikumpul:** foto anda, teks yang anda taip, nama fail atau lokasi GPS. Tiada ID pengiklanan, tiada Google Signals dan tiada ID pengguna yang dikaitkan dengan anda.
- **Anggaran lokasi:** kami tidak mengumpul lokasi GPS. Google Analytics menganggarkan negara dan bandar anda secara kasar daripada alamat IP. Mematikan suis statistik di bawah akan menghentikannya.
- **Sebab:** untuk mengetahui alat yang digunakan dan bahagian aplikasi yang boleh ditambah baik. Asas undang-undang (EEA/UK): persetujuan anda. Di tempat lain: kepentingan sah kami untuk menambah baik aplikasi.
- **EEA, UK dan Switzerland:** tiada apa-apa dikumpul melainkan anda bersetuju dalam borang persetujuan Google.
- **Matikan:** **Saya → Tetapan → Hantar statistik penggunaan tanpa nama**. Penghantaran berhenti serta-merta. "Padam data saya" juga menetapkan semula ID statistik.
- **Disimpan:** 2 bulan dalam Google Analytics, kemudian dipadam.

### 3.7 Laporan ranap (Firebase Crashlytics)
- **Yang kami kumpul:** apabila aplikasi ranap atau sesuatu alat gagal: model telefon, versi Android, versi aplikasi, tempat masalah berlaku dalam kod aplikasi, dan butiran ini sahaja: alat yang sedang dibuka, saiz foto dalam piksel (contohnya 4000×3000), jumlah memori telefon dan sama ada GPU atau CPU digunakan. Crashlytics juga menambah ID pemasangan rawak yang tidak dikaitkan dengan nama atau akaun anda.
- **Tidak sekali-kali dikumpul:** foto anda, teks yang anda taip, nama fail, laluan fail atau lokasi anda. Tiada ID pengguna.
- **Sebab:** untuk mencari dan membaiki punca ranap. Asas undang-undang (EEA/UK): persetujuan anda. Di tempat lain: kepentingan sah kami supaya aplikasi berfungsi dengan baik.
- **Suis yang sama dengan statistik penggunaan:** mematikan **Hantar statistik penggunaan tanpa nama** juga menghentikan laporan ranap dan memadam laporan yang belum dihantar. Di EEA, UK dan Switzerland, tiada apa-apa dihantar melainkan anda bersetuju dalam borang persetujuan Google.
- **Disimpan:** 90 hari dalam Firebase Crashlytics, kemudian dipadam.

## 4. Apa yang kami tidak lakukan
- Kami tidak menjual data peribadi anda.
- Kami tidak memuat naik galeri anda atau mana-mana foto yang anda tidak pilih untuk Foto profil AI.
- Kami tidak menggunakan foto anda untuk melatih model AI.
- Kami tidak menggunakan data wajah untuk mengenal pasti anda. Titik wajah yang digunakan alat kecantikan dikira pada telefon anda dan tidak disimpan atau dihantar.
- Kami tidak menggunakan ID pengiklanan, dan Kati tidak memaparkan iklan.

## 5. Perkongsian
- **Penyedia perkhidmatan** yang membantu menjalankan aplikasi: Google (Firebase, Cloud Run, Google Play), OpenAI (penghasilan imej Foto profil AI) dan fal (penghasilan imej AI sandaran, apabila OpenAI tidak tersedia atau sibuk).
- **Laporan ranap** diproses bagi pihak kami oleh Google (Firebase Crashlytics).
- **Sebab undang-undang:** kami mungkin berkongsi data jika dikehendaki oleh undang-undang.
- **Perkongsian pilihan anda:** apabila anda berkongsi foto atau klip sebelum/selepas ke aplikasi lain, seperti TikTok, Instagram, Facebook atau X, dasar privasi aplikasi itu terpakai.

## 6. Pemindahan antarabangsa
- Pelayan kami berada di Thailand. Google, OpenAI dan fal mungkin memproses data di negara lain, termasuk Amerika Syarikat.
- Jika dikehendaki, pemindahan ini dilindungi oleh klausa kontrak standard penyedia.

## 7. Tempoh simpanan
| Data | Berapa lama disimpan |
|---|---|
| Foto dan keputusan Foto profil AI | Dipadam sejurus selepas diproses di pelayan kami |
| Senarai sejarah Foto profil AI | Sehingga anda memadamnya atau menggunakan "Padam data saya" |
| Foto AI Premium dan status langganan | Disimpan sehingga anda meminta kami memadamnya; belum ada pemadaman automatik. Foto AI Premium kembali apabila anda memulihkan pembelian |
| Pek foto AI: baki foto dan nombor pesanan Google Play | Disimpan supaya boleh dipulihkan, sehingga anda meminta kami memadamnya; belum ada pemadaman automatik |
| Laporan keputusan (gaya, sebab, nombor permintaan) | Disimpan sehingga anda meminta kami memadamnya; belum ada pemadaman automatik |
| Pembilang pencegahan penyalahgunaan | Disimpan sehingga anda meminta kami memadamnya; belum ada pemadaman automatik |
| Log pelayan (dengan alamat IP) | Tidak lebih daripada 30 hari, kemudian dipadam secara automatik |
| Statistik penggunaan | 2 bulan (Google Analytics), kemudian dipadam |
| Laporan ranap | 90 hari (Firebase Crashlytics), kemudian dipadam |
| Data pada telefon anda | Sehingga anda memadamnya atau menyahpasang aplikasi |

## 8. Pilihan dan hak anda
- **Padam:** dalam aplikasi, pergi ke **Saya → Tetapan → Padam data saya**. Ini membuang kegemaran, tetapan dan sejarah Foto profil AI pada telefon anda dan pada pelayan kami, serta menetapkan semula ID statistik. Foto yang disimpan, langganan Premium, baki foto AI dan nombor pesanan pek dikekalkan. Lihat [Cara memadam data anda](delete.html).
- **Statistik penggunaan:** matikan di **Saya → Tetapan → Hantar statistik penggunaan tanpa nama**.
- **Laporan ranap:** dimatikan dengan suis yang sama. "Padam data saya" juga memadam laporan ranap yang belum dihantar.
- **Nyahpasang:** menyahpasang aplikasi membuang semua data aplikasi pada telefon anda.
- **Hak anda:** bergantung pada tempat anda tinggal (contohnya GDPR di EEA/UK, PDPA di Malaysia atau Thailand, UU PDP di Indonesia, LGPD di Brazil atau PDPD Vietnam), anda mungkin berhak mengakses, membetulkan, memadam, membantah atau mengehadkan pemprosesan data anda, dan membuat aduan kepada pihak berkuasa perlindungan data.
- Untuk menggunakan hak ini, e-mel {EMAIL} dengan subjek "Kati privacy".

## 9. Kanak-kanak
- Kati tidak ditujukan kepada kanak-kanak bawah 13 tahun, atau bawah umur minimum di negara anda.
- Kami tidak sengaja mengumpul data kanak-kanak. Jika anda percaya seorang kanak-kanak telah menggunakan Foto profil AI, hubungi kami dan kami akan memadam data berkaitan.

## 10. Keselamatan
- **Semasa dihantar:** data disulitkan dengan HTTPS.
- **Di pelayan:** akses dihadkan, dan kunci disimpan dalam Google Secret Manager.
- Tiada kaedah yang 100% selamat, tetapi kami menyimpan data seminimum mungkin.

## 11. Perubahan
Jika kami menukar dasar ini, kami akan mengemas kini tarikh berkuat kuasa dan, bagi perubahan penting, memberitahu anda dalam aplikasi.

## 12. Hubungi
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== terms
# Terma Penggunaan Kati

**Tarikh berkuat kuasa:** {DATE}
**Penyedia:** Nakarin Kachatan (Lingora Lab), Thailand ("kami")
**Hubungi:** {EMAIL}

Dengan memuat turun atau menggunakan Kati ("aplikasi"), anda bersetuju dengan Terma ini. Jika anda tidak bersetuju, sila jangan gunakan aplikasi. [Dasar Privasi](privacy.html) kami menerangkan cara kami mengendalikan data.

## 1. Siapa boleh menggunakan Kati
- Anda mesti berumur sekurang-kurangnya 13 tahun, atau umur minimum di negara anda.
- Jika anda bawah 18 tahun, anda perlukan kebenaran ibu bapa atau penjaga untuk membeli Kati Premium.

## 2. Foto anda
- **Anda kekal sebagai pemilik.** Anda memiliki foto yang anda sunting dan keputusan yang anda hasilkan.
- **Apa yang boleh kami lakukan:** kami menggunakan foto anda hanya untuk menyediakan ciri yang anda minta. Kebanyakan suntingan berlaku pada telefon anda.
- **Foto profil AI:** apabila menggunakan Foto profil AI, anda memberi kami dan penyedia AI kami kebenaran terhad untuk memproses foto yang anda pilih, hanya untuk menghasilkan keputusan anda. Kami memadamnya selepas itu, seperti diterangkan dalam Dasar Privasi.
- **Tanggungjawab anda:** anda mesti berhak menggunakan setiap foto yang anda sunting, termasuk mendapat persetujuan orang di dalamnya.

## 3. Penggunaan yang dibenarkan
Anda bersetuju untuk tidak menggunakan Kati untuk:
- menyunting atau berkongsi foto orang lain dengan cara yang mengganggu, memalukan atau menipu mereka, atau tanpa kebenaran mereka apabila persetujuan diperlukan;
- menghasilkan kandungan seksual yang melibatkan sesiapa bawah 18 tahun, atau kandungan seksual orang sebenar tanpa persetujuan mereka;
- menyamar sebagai orang lain, membuat dokumen pengenalan palsu atau melakukan penipuan. Alat foto pasport hanya untuk membuat foto tulen anda sendiri bagi permohonan rasmi;
- melanggar undang-undang atau hak cipta, tanda dagangan atau privasi sesiapa;
- membongkar, menyalin atau menjual semula aplikasi, menyalahgunakan foto AI, atau cuba memintas pembelian atau semakan keselamatan.

Kami boleh menggantung ciri AI bagi pemasangan yang melanggar peraturan ini. Anda boleh melaporkan keputusan AI dengan "Laporkan hasil ini".

## 4. Imej suntingan dan keputusan AI
- Alat kecantikan, bentuk wajah, bentuk badan dan AI mengubah rupa orang. Keputusan ialah suntingan kreatif, bukan gambaran sebenar. Sila berfikir dahulu sebelum berkongsi.
- Keputusan AI dihasilkan secara automatik dan mungkin mengandungi kesilapan. Kami tidak menjamin sebarang keputusan tertentu.
- **Foto pasport:** kami mengikut peraturan saiz yang diterbitkan, tetapi setiap pihak berkuasa memutuskan apa yang diterima. Sila semak keperluan semasa pejabat yang anda mohon. Kami tidak bertanggungjawab jika foto ditolak.

## 5. Kati Premium dan foto AI
- **Langganan:** Kati Premium dijual melalui Google Play sebagai langganan yang diperbaharui secara automatik (mingguan, bulanan atau tahunan). Harga dipaparkan dalam aplikasi dan di Google Play sebelum anda membeli.
- **Bil:** Google Play mengenakan caj pada akaun anda apabila pembelian disahkan dan pada permulaan setiap tempoh pembaharuan, melainkan anda membatalkan sekurang-kurangnya 24 jam sebelum tempoh tamat.
- **Membatalkan:** anda boleh membatalkan bila-bila masa di Google Play → Pembayaran & langganan. Anda kekal Premium sehingga akhir tempoh yang telah dibayar.
- **Bayaran balik:** dikendalikan di bawah dasar bayaran balik Google Play. Kami tidak boleh membuat bayaran balik secara terus.
- **Percubaan percuma:** jika percubaan percuma ditawarkan, ia bertukar menjadi langganan berbayar apabila tamat melainkan anda membatalkan sebelum itu.
- **Foto AI dan percubaan percuma:** percubaan percuma tidak termasuk foto AI. Foto AI bermula pada tempoh berbayar pertama.
- **Foto AI:** Premium memberi foto AI bagi setiap tempoh bil (bulanan atau mingguan) seperti dipaparkan dalam aplikasi. Foto AI Premium yang tidak digunakan tidak dibawa ke tempoh seterusnya. Foto AI tiada nilai tunai dan tidak boleh dipindah kepada orang lain atau dijual. Foto AI Premium kembali pada pemasangan baharu apabila anda memulihkan pembelian.
- **Pek foto AI:** pek ialah pembelian sekali melalui Google Play, bukan langganan, dan tidak diperbaharui. Google Play menunjukkan harga sebelum anda membeli. Foto pek tidak luput, tiada nilai tunai dan tidak boleh dipindahkan kepada orang lain. Jika anda memadam aplikasi atau menukar telefon, anda boleh memulihkan baki foto pek dengan nombor pesanan Google Play di **Saya → Tetapan → Pulihkan pek foto AI**. Pek harga ahli hanya untuk ahli Premium: jika dibeli tanpa Premium, pek tidak memberi foto dan bayaran dikembalikan melalui Google Play. Bayaran yang belum selesai memberi foto selepas Google Play mengesahkannya.
- **Perubahan:** kami mungkin menukar ciri atau harga Premium pada masa hadapan. Perubahan harga akan mengikut peraturan Google Play untuk memaklumkan pelanggan.

## 6. Versi percuma
- Versi percuma mungkin menambah logo Kati pada foto yang disimpan.
- Sesetengah alat membenarkan anda mencuba ciri Premium sebelum menyimpan. Menyimpannya memerlukan Premium.

## 7. Aplikasi kami
- Kati, reka bentuk, logo dan maskotnya (Mochi) adalah milik kami.
- Kami memberi anda lesen peribadi, bukan eksklusif dan tidak boleh dipindah untuk menggunakan aplikasi bagi tujuan peribadi bukan komersial, serta penggunaan komersial foto suntingan anda sendiri, seperti foto produk untuk kedai anda.
- Kati mengandungi komponen sumber terbuka di bawah lesen masing-masing, disenaraikan di Tetapan → Lesen sumber terbuka.

## 8. Perkhidmatan pihak ketiga
- Kati menggunakan perkhidmatan daripada Google (Google Play, Firebase), OpenAI dan fal.
- Apabila anda berkongsi ke aplikasi seperti TikTok, Instagram, Facebook atau X, terma aplikasi itu terpakai. Kami tidak bertanggungjawab atas perkhidmatan tersebut.

## 9. Penafian
Kati disediakan "seadanya" dan "sebagaimana tersedia". Setakat yang dibenarkan undang-undang, kami tidak memberi jaminan bahawa aplikasi bebas ralat, sentiasa tersedia atau sesuai untuk tujuan tertentu.

## 10. Had liabiliti
- Setakat yang dibenarkan undang-undang, kami tidak bertanggungjawab atas kerugian tidak langsung atau berbangkit, atau kehilangan data atau foto. Sila buat salinan sandaran foto yang penting bagi anda.
- Jumlah liabiliti kami kepada anda terhad kepada jumlah yang anda bayar untuk Kati Premium dan pek foto AI dalam 12 bulan sebelum tuntutan.
- Tiada apa-apa dalam Terma ini mengehadkan hak anda di bawah undang-undang perlindungan pengguna yang tidak boleh diketepikan.

## 11. Berhenti menggunakan
- Anda boleh berhenti menggunakan Kati bila-bila masa dengan menyahpasangnya. Ingat juga untuk membatalkan langganan di Google Play.
- Kami mungkin berhenti menawarkan aplikasi atau sesetengah ciri. Jika kami menghentikan ciri berbayar, kami akan cuba memberi notis yang munasabah.

## 12. Perubahan pada Terma
- Kami mungkin mengemas kini Terma ini. Kami akan menukar tarikh berkuat kuasa dan, bagi perubahan penting, memberitahu anda dalam aplikasi.
- Jika anda terus menggunakan Kati selepas perubahan berkuat kuasa, anda menerima Terma baharu.

## 13. Undang-undang yang mentadbir
- Terma ini ditadbir oleh undang-undang Thailand.
- Jika anda pengguna yang tinggal di negara lain, anda kekal mendapat perlindungan undang-undang tempatan anda.

## 14. Hubungi
Nakarin Kachatan (Lingora Lab) · Thailand · {EMAIL}

=== delete
# Cara memadam data Kati anda

**Aplikasi:** Kati AI Photo Editor (pakej `com.kati.photo`) · **Penyedia:** Nakarin Kachatan (Lingora Lab)

## Padam dalam aplikasi
1. Buka Kati dan ketik **Saya** di bahagian bawah.
2. Ketik **Tetapan** (ikon gear).
3. Tatal ke bawah dan ketik **Padam data saya**.
4. Baca senarai dan ketik **Padam data**. Anda perlukan sambungan internet.

## Apa yang dipadam
- Kegemaran (penapis, gaya, resipi) dan semua tetapan pada telefon anda.
- Sejarah Foto profil AI anda, pada telefon dan pada pelayan kami.
- ID statistik penggunaan tanpa nama (ID baharu dibuat).
- Laporan ranap pada telefon anda yang belum dihantar.

## Apa yang dikekalkan
- Foto yang anda simpan ke telefon (padam dalam galeri).
- Langganan Premium anda (urus atau batalkan di Google Play → Pembayaran & langganan).
- Baki foto AI, pek foto AI berserta nombor pesanan Google Play (supaya boleh dipulihkan), dan pembilang kecil pencegahan penyalahgunaan tanpa foto atau butiran peribadi (disimpan sehingga anda meminta kami memadamnya; belum ada pemadaman automatik).
- Log pelayan dengan alamat IP anda (dipadam secara automatik dalam 30 hari).
- Dalam versi semasa (0.1.0), salinan foto di dalam aplikasi yang mungkin disandarkan oleh Android ke Google Drive anda sendiri. Anda boleh memadamnya dalam tetapan sandaran Google Drive.

Foto yang digunakan untuk Foto profil AI tidak pernah disimpan: foto dipadam dari pelayan kami sejurus selepas gambar siap dihasilkan.

## Tanpa aplikasi
Jika anda tidak lagi mempunyai aplikasi, e-mel **{EMAIL}** dengan subjek "Kati delete my data". Kami membalas dalam 30 hari. Menyahpasang aplikasi membuang semua data aplikasi pada telefon anda.

[Dasar Privasi](privacy.html) · [Terma Penggunaan](terms.html)
