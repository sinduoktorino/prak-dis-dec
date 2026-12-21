```text
NIM     : 255410033
Nama    : Mohamad Sindu Oktorino
```

## A. Tujuan Praktikum

Praktikum ini bertujuan untuk memahami konsep teknologi Peer-to-Peer (P2P) melalui praktik komunikasi langsung antar node menggunakan socket TCP di Python, simulasi mekanisme pencarian data terdesentralisasi menggunakan Distributed Hash Table (DHT), serta pembacaan dan analisis metadata file torrent.

## B. Dasar Teori

Teknologi Peer-to-Peer (P2P) adalah arsitektur jaringan terdistribusi yang menghubungkan sekumpulan node secara langsung tanpa server perantara terpusat, sehingga setiap node dapat berperan sekaligus sebagai client dan server untuk layanan seperti berbagi file, aplikasi chat, maupun gim. Dalam pencarian data tanpa server pusat, P2P memanfaatkan Distributed Hash Table (DHT) yang memetakan identitas node dan kunci data ke ruang hash tertentu sehingga permintaan pencarian dapat diarahkan langsung ke node penanggung jawab terdekat. Sementara itu, pada sistem berbagi file BitTorrent, pertukaran data antar peer dikoordinasikan menggunakan file metadata berekstensi `.torrent` berformat Bencode yang memuat informasi tracker, daftar potongan file (pieces), serta nilai info hash sebagai pengenal unik file dalam jaringan swarm.

## C. Praktikum

### 0. Pengantar Teknologi P2P

Teknologi P2P memungkinkan setiap komputer atau node berkomunikasi langsung satu sama lain dengan peran ganda sebagai penyedia layanan (server) dan peminta layanan (client). Pendekatan ini menghilangkan ketergantungan pada satu server pusat dan menjadi dasar dari sistem komunikasi antar peer, mekanisme routing DHT, serta distribusi file berukuran besar melalui protokol BitTorrent.

### 1. Koneksi antar nodes

#### Kode Program simple_chat.py

<img src="images/simplepy.png" width="600">

Pembahasan: Program `simple_chat.py` mengimplementasikan chat P2P sederhana menggunakan TCP socket (`AF_INET`, `SOCK_STREAM`) dan `threading` agar setiap node dapat mendengarkan sekaligus mengirim pesan secara bersamaan. Proses membuka port dilakukan melalui `server_socket.bind(('0.0.0.0', port_saya))` yang dilanjutkan dengan `listen(1)` dan `accept()` di fungsi `terima_pesan` untuk port penerima, serta melalui `client_socket.connect((ip_tujuan, port_tujuan))` di fungsi `kirim_pesan` untuk koneksi keluar menuju port peer tujuan. Penerimaan pesan ditangani oleh `terima_pesan` pada daemon thread yang terus membaca data berukuran hingga 1024 byte menggunakan `koneksi.recv(1024)` dan mendekodekannya dari UTF-8, sedangkan pengiriman pesan ditangani oleh `kirim_pesan` yang membaca input pengguna lalu mengirimkannya melalui `client_socket.sendall(pesan.encode('utf-8'))` sampai pengguna mengetik `keluar`.

#### Pengujian Koneksi Sebelum Peer Aktif

<img src="images/langkah1.png" width="600">

Pembahasan: Saat `simple_chat.py` dijalankan pertama kali pada terminal dengan port lokal `5002` dan diarahkan ke target `localhost` port `5001`, server lokal berhasil mendengarkan pada port `5002`. Namun proses koneksi client langsung gagal dengan pesan `[WinError 10061] No connection could be made because the target machine actively refused it` karena belum ada peer lain yang aktif mendengarkan pada port `5001`.

#### Pengujian Chat pada Peer Pertama

<img src="images/langkah2.png" width="600">

Pembahasan: Terminal peer pertama dijalankan menggunakan `python simple_chat.py` dengan port lokal `5001` dan diarahkan menuju peer tujuan `localhost` port `5002`. Setelah koneksi ke port `5002` berhasil dan server lokal juga menerima koneksi masuk dari peer `('127.0.0.1', 51246)`, pengguna mengetikkan pesan `Halo Saya Sindu` dan `UTDI josjis` untuk dikirimkan ke peer tujuan.

#### Pengujian Chat pada Peer Kedua

<img src="images/langkah3.png" width="600">

Pembahasan: Terminal peer kedua dijalankan pada port lokal `5002` dan diarahkan ke `localhost` port `5001` hingga terbentuk koneksi dua arah dengan peer pertama yang terhubung dari alamat `('127.0.0.1', 51235)`. Pesan yang dikirim dari peer pertama langsung tampil di terminal peer kedua sebagai `[Peer]: Halo Saya Sindu` dan `[Peer]: UTDI josjis`, membuktikan komunikasi P2P antar node berhasil berjalan.

### 2. DHT (Distributed Hash Table)

#### Kode Program dht.py

<img src="images/dhtpy.png" width="600">

Pembahasan: Program `dht.py` mensimulasikan Distributed Hash Table berbentuk cincin (ring) berkapasitas ruang ID 8-bit (`0` hingga `255`) dengan mengambil dua digit heksadesimal terakhir dari hash SHA-1 melalui fungsi `hitung_hash_8bit`. Class `NodeP2P` merepresentasikan setiap node beserta ID dan kamus `penyimpanan_lokal`, sedangkan class `LingkaranDHT` mengurutkan node berdasarkan ID menaik, menentukan node penanggung jawab dengan `cari_node_terdekat`, serta mengelola penyimpanan dan pencarian data melalui `simpan_data` dan `cari_data`.

#### Pengujian Simulasi DHT

<img src="images/langkah4.png" width="600">

Pembahasan: Eksekusi `python dht.py` membentuk tiga node dengan urutan pada cincin yaitu `Node C` (`92`), `Node A` (`129`), dan `Node B` (`217`), lalu menyimpan `tugas_jaringan.pdf` (Key ID `115`) dan `foto_makrab.jpg` (Key ID `124`) ke `Node A` (`129`) serta `source_code.py` (Key ID `159`) ke `Node B` (`217`). Saat pencarian dijalankan, `tugas_jaringan.pdf` dan `source_code.py` berhasil ditemukan pada node tujuannya masing-masing, sedangkan `praktikum.py` (Key ID `68`) diarahkan ke `Node C` (`92`) dan menghasilkan status `[GAGAL]` karena file tersebut memang belum pernah disimpan.

#### Mekanisme dan Algoritma Pencarian Data DHT

Pembahasan: Dalam mekanisme DHT, pencarian data pada node lain dapat dilakukan tanpa indeks terpusat karena baik nama node maupun nama file dipetakan menggunakan fungsi hash yang sama sehingga setiap node mengetahui aturan penentuan lokasi data secara deterministik. Saat sebuah data dicari, permintaan cukup dirutekan ke node pertama dalam urutan ring yang memiliki ID lebih besar atau sama dengan Key ID data, atau berputar kembali ke node ber-ID paling kecil apabila Key ID melebihi ID node terbesar.

```text
Input  : nama_file, daftar_node (terurut menaik berdasarkan node.id)
Proses :
  key_data <- hitung_hash_8bit(nama_file)
  node_target <- node pertama di daftar_node dengan node.id >= key_data
  jika tidak ditemukan node dengan node.id >= key_data:
    node_target <- daftar_node[0]
  jika key_data tersedia di node_target.penyimpanan_lokal:
    kembalikan konten data dari node_target
  selain itu:
    tampilkan pesan data tidak ditemukan di jaringan
```

### 3. Torrent

#### Kode Awal read_torrent.py

<img src="images/readpy1.png" width="600">

Pembahasan: Program `read_torrent.py` pada versi awal membaca file `.torrent` dalam mode biner menggunakan pustaka `bcoding.bdecode` untuk mengurai data berformat Bencode, dengan nama file target yang masih ditulis langsung di dalam kode yaitu `linuxmint-27-cinnamon-64bit.iso.torrent`. Dari dictionary hasil dekode, fungsi `baca_metadata_torrent` mengambil URL tracker pada key `announce` serta metadata utama pada key `info` yang meliputi nama file, ukuran file, ukuran tiap piece, perhitungan `info_hash` menggunakan SHA-1 dari `info` yang di-encode ulang, dan jumlah total potongan file.

#### Modifikasi Argumen CLI read_torrent.py

<img src="images/readpy2.png" width="600">

Pembahasan: Program `read_torrent.py` kemudian dimodifikasi agar lebih fleksibel dengan mengimpor modul `sys` untuk menerima nama file `.torrent` sebagai argumen baris perintah. Pemeriksaan `if len(sys.argv) < 2:` ditambahkan untuk menampilkan petunjuk pemakaian apabila argumen file tidak disertakan, sementara jika argumen diberikan maka nilai `sys.argv[1]` diteruskan ke fungsi `baca_metadata_torrent`.

#### Pengujian Pembacaan Metadata Torrent

<img src="images/langkah5.png" width="600">

Pembahasan: Menjalankan perintah `python read_torrent.py linuxmint-27-cinnamon-64bit.iso.torrent` menampilkan tracker URL `udp://tracker.opentrackr.org:1337/announce`, nama file `linuxmint-27-cinnamon-64bit.iso`, ukuran file `3322363904 bytes`, ukuran piece `4194304 bytes`, info hash `ded1f2c20a8d0ddf05714362dedae1cd0c383964`, dan total `793 potongan`. Output tersebut muncul karena struktur file `.torrent` menyimpan alamat tracker pada kunci `announce` serta detail file di dalam kamus `info`, di mana `info_hash` dihitung dari SHA-1 kamus `info` dalam format Bencode dan total potongan diperoleh dari panjang byte field `pieces` dibagi `20` karena setiap potongan diwakili satu hash SHA-1 sepanjang 20 byte.

## D. Kesimpulan

Dari praktikum ini dapat disimpulkan bahwa teknologi P2P memungkinkan komunikasi serta pertukaran data secara langsung antar node tanpa ketergantungan pada server perantara terpusat. Implementasi socket TCP dengan threading pada `simple_chat.py` memperlihatkan bagaimana satu node berperan ganda sebagai server dan client secara bersamaan, simulasi cincin hash 8-bit pada `dht.py` menjelaskan dasar routing dan pencarian data terdesentralisasi secara deterministik, sedangkan pembacaan file `.torrent` melalui `read_torrent.py` menunjukkan cara informasi tracker, info hash, dan potongan file disimpan dalam format Bencode untuk mendukung distribusi file pada jaringan BitTorrent.
