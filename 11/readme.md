```text
NIM     : 255410033
Nama    : Mohamad Sindu Oktorino
```

## A. Tujuan Praktikum

Praktikum ini bertujuan untuk memahami konsep dasar sistem terdesentralisasi, blockchain, dan Web 3.0, mempraktikkan mekanisme hashing serta pembentukan rantai blok secara sederhana menggunakan Python, dan mengenal penggunaan dompet MetaMask serta jaringan uji coba Ethereum Sepolia.

## B. Dasar Teori

Sistem terdesentralisasi merupakan arsitektur yang mendelegasikan kontrol dan pengambilan keputusan kepada sekumpulan node yang saling terhubung tanpa otoritas pusat tunggal. Blockchain adalah salah satu teknologi untuk merealisasikan konsep tersebut melalui rangkaian blok data yang saling terhubung dan dikunci menggunakan fungsi hash kriptografis seperti SHA-256, sedangkan Web 3.0 merupakan visi generasi internet terdesentralisasi yang memberikan kendali penuh atas data serta aset kepada pengguna, salah satunya melalui jaringan publik Ethereum.

## C. Praktik

### 0. Pengantar

#### Cara Kerja Blockchain

<img src="images/langkah2.png" width="600">

Pembahasan: Pengujian fungsi hashlib.sha256 di Python terhadap string "UTDI" dan "Fakultas Teknologi Informasi" menghasilkan nilai hash heksadesimal sepanjang 64 karakter yang unik untuk masing-masing masukan. Dari proses ini dapat disimpulkan bahwa fungsi hash bersifat deterministik dan menghasilkan keluaran berukuran tetap yang berubah drastis apabila teks masukan berbeda.

### 1. Tugas 1

#### CoreBlockchain.py

<img src="images/core.png" width="600">

Pembahasan: File CoreBlockchain.py mendefinisikan struktur satu blok melalui class CoreBlockchain yang menyimpan atribut idx, timestamp, data, previous_hash, nonce, serta hash. Nilai hash dihitung pada metode count_hash dengan menggabungkan seluruh isi atribut blok lalu mengenkripsinya menggunakan algoritma SHA-256.

#### UtdiBlockchain.py

<img src="images/utdi.png" width="600">

Pembahasan: File UtdiBlockchain.py mengelola rantai blok melalui class UtdiBlockchain yang langsung membentuk blok pertama atau blok genesis bernomor indeks 0 dengan previous_hash bernilai "0" saat inisialisasi. Metode add_block kemudian menambahkan blok baru dengan mengisi previous_hash menggunakan nilai hash dari blok terakhir sehingga setiap blok saling terkunci.

#### blockchain_demo_01.py

<img src="images/block.png" width="600">

Pembahasan: File blockchain_demo_01.py membuat objek UtdiBlockchain, menambahkan dua data transaksi baru ke dalam rantai, lalu melakukan perulangan untuk menampilkan indeks, data transaksi, hash sebelumnya, dan hash sekarang dari setiap blok.

#### Jalankan Demo

<img src="images/langkah3.png" width="600">

Pembahasan: Eksekusi perintah uv run python blockchain_demo_01.py menampilkan tiga blok berurutan mulai dari Blok #0 hingga Blok #2. Terlihat bahwa nilai Hash Sebelumnya pada Blok #1 identik dengan Hash Sekarang milik Blok #0, dan nilai Hash Sebelumnya pada Blok #2 identik dengan Hash Sekarang milik Blok #1, sehingga integritas rantai blok terjaga.

### 2. Tugas 2 | Jelaskan berbagai source code di atas

Pembahasan: Ketiga file tersebut membentuk simulasi blockchain sederhana secara terstruktur, di mana CoreBlockchain.py berperan sebagai cetakan objek blok beserta penghitung hash SHA-256, UtdiBlockchain.py mengatur pembuatan blok genesis serta penyambungan blok baru ke hash blok sebelumnya, dan blockchain_demo_01.py bertindak sebagai skrip utama untuk mengisi data transaksi sekaligus menampilkan hasil rantai blok yang telah terbentuk.

### 2. Pengenalan Blockchain dan Ethereum

<img src="images/langkah4.png" width="600">

Pembahasan: Situs resmi MetaMask pada alamat metamask.com menyediakan dompet kripto berbasis self-custodial yang digunakan untuk membuat dan mengelola akun pada jaringan blockchain Ethereum.

#### Pilihlah sesuai browser

<img src="images/langkah5.png" width="600">

Pembahasan: Halaman unduhan MetaMask menyediakan pilihan ekstensi untuk berbagai peramban seperti Chrome, Firefox, Brave, Opera, dan Edge sehingga pengguna dapat memilih sesuai peramban yang dipakai.

#### Klik pada Add Chrome

<img src="images/langkah6.png" width="600">

Pembahasan: Halaman MetaMask pada Chrome Web Store dibuka lalu tombol Tambahkan ke Chrome dipilih untuk memulai pemasangan ekstensi dompet pada peramban.

#### Klik pada Add

<img src="images/langkah7.png" width="600">

Pembahasan: Kotak dialog izin ekstensi muncul untuk meminta persetujuan akses situs dan notifikasi, kemudian tombol Add extension ditekan agar MetaMask terpasang.

#### Kemudian klik pada MetaMask

<img src="images/langkah8.png" width="600">

Pembahasan: Setelah ekstensi terbuka, halaman awal MetaMask menampilkan pilihan metode pembuatan atau pemulihan dompet, dan opsi Use Secret Recovery Phrase dipilih untuk membuat dompet baru.

#### Klik pada Continue. Kemudian pilih Create a new wallet. Pilih:

<img src="images/langkah9.png" width="600">

Pembahasan: Setelah mengatur kata sandi dan memvalidasi frasa pemulihan rahasia, MetaMask menampilkan pemberitahuan Your wallet is ready yang menandakan dompet siap digunakan dengan menekan Open wallet.

#### Account bisa dilihat di bagian kiri atas:

<img src="images/langkah12.png" width="600">

Pembahasan: Halaman utama MetaMask menampilkan nama akun di sudut kiri atas beserta alamat dompet untuk berbagai jaringan seperti Ethereum, Bitcoin, Solana, Tron, dan Stellar.

#### Nama account dapat diubah dengan memilih pada Account 1 dan kemudian memilih Rename:

<img src="images/langkah13.png" width="600">

Pembahasan: Melalui menu opsi pada daftar akun di MetaMask, fitur Rename dapat dipilih untuk mengganti nama akun bawaan agar lebih mudah dikenali.

#### Ubah Networks di MetaMask menjadi Sepolia, akses menu MetaMask, pilih Networks, kemudian aktifkan Show test networks dan pilih Sepolia:

<img src="images/langkah14.png" width="600">
<img src="images/se.png" width="600">

Pembahasan: Jaringan uji coba Sepolia dicari dan ditambahkan melalui pengaturan Networks pada MetaMask hingga akun berpindah ke Network: Sepolia dan menampilkan saldo SepoliaETH untuk keperluan pengujian tanpa dana asli.

#### Mining

<img src="images/langkah16.png" width="600">

Pembahasan: Halaman Chainlink Faucets dibuka untuk meminta token uji coba, kemudian dompet MetaMask dihubungkan melalui jendela Connect your wallet sebagai langkah otentikasi penerima token.

#### Mining 2

<img src="images/langkah17.png" width="600">
<img src="images/Langkah19.png" width="600">

Pembahasan: Setelah alamat dompet terhubung dan tombol Get tokens ditekan, proses pengiriman token testnet diproses hingga status Finished menampilkan tanda Success beserta Transaction Hash untuk pengiriman 25 LINK di jaringan Ethereum Sepolia.

### 3. Tugas 3

1. Jelaskan beberapa istilah berikut ini:
    a. DApps
    b. NFT
    c. DEX
    d. Tokenization
    e. Stablecoins
2. Jika anda akan membangun DApps di Ethereum, peranti pengembangan apa yang
akan anda gunakan? Jelaskan mengapa anda memilih peranti pengembangan
tersebut selengkap mungkin.

Jawaban:

DApps atau Decentralized Applications adalah aplikasi yang logika backend-nya berjalan di atas jaringan blockchain melalui smart contract sehingga tidak bergantung pada server pusat tunggal. NFT atau Non-Fungible Token adalah aset digital unik pada blockchain yang membuktikan kepemilikan atas suatu karya atau item tertentu dan tidak dapat dipertukarkan secara setara satu sama lain. DEX atau Decentralized Exchange merupakan platform pertukaran aset kripto secara langsung antar pengguna melalui smart contract tanpa perantara terpusat. Tokenization adalah proses merepresentasikan hak kepemilikan atas aset nyata maupun digital ke dalam bentuk token di atas blockchain. Stablecoins adalah jenis mata uang kripto yang nilainya dipatok pada aset stabil seperti dolar Amerika Serikat atau emas agar volatilitas harganya tetap rendah.

Apabila membangun DApps di Ethereum, peranti pengembangan yang dipilih adalah bahasa Solidity untuk menulis smart contract, Hardhat sebagai kerangka kerja pengembangan untuk kompilasi, pengujian lokal, dan deployment, MetaMask sebagai dompet penghubung transaksi pengguna di jaringan Sepolia maupun mainnet, serta pustaka Ethers.js yang dipadukan dengan React pada sisi antarmuka web. Perangkat tersebut dipilih karena memiliki dukungan komunitas yang luas, proses pengujian lokal yang cepat sebelum kontrak diterbitkan ke jaringan publik, keamanan tipe dan alat debugging yang lengkap pada Hardhat, serta kemudahan integrasi antara antarmuka pengguna web dengan dompet MetaMask melalui Ethers.js.

## D. Kesimpulan

Dari praktikum ini dapat disimpulkan bahwa blockchain mewujudkan sistem terdesentralisasi dengan menghubungkan setiap blok menggunakan nilai hash kriptografis dari blok sebelumnya sehingga perubahan data dapat langsung terdeteksi. Selain memahami cara kerja rantai blok melalui implementasi Python pada UtdiBlockchain, penggunaan dompet MetaMask dan jaringan uji coba Ethereum Sepolia dengan faucet memberikan fondasi praktis untuk berinteraksi dengan ekosistem Web 3.0 serta pengembangan smart contract dan DApps pada tahap selanjutnya.
