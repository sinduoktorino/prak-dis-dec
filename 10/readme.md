```text
Nim     : 255410033
Nama    : Mohamad Sindu Oktorino
```

## A. Tujuan Praktikum

Praktikum ini bertujuan untuk memahami konsep data terdistribusi serta penerapannya dalam mengelola skalabilitas dan ketersediaan tinggi menggunakan YugabyteDB di lingkungan Linux melalui WSL, meliputi proses instalasi, pembentukan kluster multi-node, pengaturan toleransi kesalahan, hingga pengujian mekanisme sharding dan pembagian tablet.

## B. Dasar Teori

Data terdistribusi adalah strategi pengelolaan basis data yang menyebarkan data ke beberapa node untuk meningkatkan skalabilitas dan high availability. YugabyteDB membagi tabel secara deterministik berdasarkan primary key menjadi unit penyimpanan bernama tablet melalui proses sharding, yang terbagi menjadi range sharding untuk menjaga urutan data serta efisien pada query rentang dan hash sharding untuk menyebarkan data secara merata di seluruh node meskipun tidak optimal untuk pembacaan rentang.

## C. Praktikum

### 0. Pengantar

<img src="images/yugadbweb.png" width="500">

**Pembahasan:** Halaman resmi unduhan YugabyteDB pada alamat `https://download.yugabyte.com` menyediakan paket instalasi untuk berbagai sistem operasi termasuk Linux serta pilihan versi STS dan LTS, di mana praktikum ini menggunakan rilis LTS untuk menjaga stabilitas dan dukungan jangka panjang.

### 1. Install

<img src="images/installwget.png" width="500">
<img src="images/tar.png" width="500">

**Pembahasan:** Paket `yugabyte-2025.2.3.0-b149-linux-x86_64.tar.gz` diunduh melalui lingkungan WSL menggunakan perintah `wget` ke direktori kerja, kemudian diekstrak dengan utilitas `tar` hingga seluruh file biner dan pustaka YugabyteDB tersedia.

#### mv YugaDB

<img src="images/mvyuga.png" width="500">

**Pembahasan:** Direktori hasil ekstraksi ditempatkan pada `~/software/dbms/` dan dibuatkan symlink `yugabytedb` yang mengarah ke `yugabyte-2025.2.3.0` agar akses ke folder instalasi menjadi lebih ringkas dan konsisten.

#### post_install.sh

<img src="images/pass.png" width="500">

**Pembahasan:** Skrip `./post_install.sh` dijalankan dari dalam direktori `~/software/dbms/yugabytedb/bin` untuk memverifikasi integritas pustaka kriptografi serta konfigurasi biner, hingga proses selesai dengan status `INSTALL PASSED`.

#### Ubah ulimit

<img src="images/ubahulimit.png" width="500">

**Pembahasan:** Konfigurasi batas sumber daya sistem seperti `nofile`, `nproc`, `stack`, dan `memlock` ditambahkan melalui `ulimit` pada `~/.bashrc` lalu dimuat ulang dengan `source ~/.bashrc` agar sesuai dengan kebutuhan operasional YugabyteDB di WSL.

#### Buat File Env Variabel

<img src="images/path.png" width="500">

**Pembahasan:** File environment variable dibuat pada `~/env/bash/dbms/yugabytedb` untuk mengekspor jalur direktori `bin`, `postgres/bin`, dan `tools` milik YugabyteDB ke dalam variabel `PATH`.

#### YugaDB CLI

<img src="images/yugacli.png" width="500">

**Pembahasan:** Setelah memuat environment variable menggunakan perintah `source`, antarmuka baris perintah `yugabyted --help` berhasil dijalankan untuk memastikan CLI manajemen kluster YugabyteDB siap digunakan.

### 2. Buat Kluster

<img src="images/node123.png" width="500">

**Pembahasan:** Kluster lokal dibangun menggunakan tiga node yaitu `node1`, `node2`, dan `node3` yang masing-masing berjalan pada alamat `127.0.0.1`, `127.0.0.2`, dan `127.0.0.3` dengan zona ketersediaan berbeda, serta hasil pemeriksaan `yugabyted status` menunjukkan seluruh node berstatus `Running`, `YSQL Status: Ready`, dan `Replication Factor: 3` dalam satu `Universe UUID` yang sama.

#### Fault Tolerance

<img src="images/faulttolerance.png" width="500">

**Pembahasan:** Perintah `yugabyted configure data_placement` pada `node1` dengan opsi `--fault_tolerance=zone` berhasil diterapkan sehingga kluster utama mampu bertahan dari maksimal satu kegagalan availability zone.

#### Web Localhost

<img src="images/webyugadb.png" width="500">

**Pembahasan:** Antarmuka web manajemen kluster YugabyteDB dapat diakses melalui browser pada alamat `http://localhost:15433` dan menampilkan ringkasan universe yang berisi tiga node aktif, replication factor bernilai 3, tingkat fault tolerance availability zone, serta jumlah tablet yang berjalan.

### 3. Sharding

#### Range Sharding

<img src="images/yqslh.png" width="500">

**Pembahasan:** Koneksi ke basis data dilakukan melalui `ysqlsh` untuk membuat tabel `user_range` dengan primary key `id ASC`, lalu memasukkan enam baris data yang tersimpan secara terurut berdasarkan nilai kunci utama.

#### Split

<img src="images/yqslh1.png" width="500">

**Pembahasan:** Tabel `users` dibuat menggunakan klausa `SPLIT AT VALUES ((3), (6), (9))` sehingga langsung terpecah menjadi empat tablet, berbeda dengan tabel `user_range` tanpa split yang secara bawaan hanya memiliki satu tablet sebagaimana terlihat pada hasil query `yb_table_properties`.

#### Query 1

<img src="images/yqslh2.png" width="500">

**Pembahasan:** Hasil `EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_range` menunjukkan operasi `Seq Scan` yang memindai seluruh enam baris pada penyimpanan dengan waktu eksekusi sekitar `1.282 ms`.

#### Query 2

<img src="images/yqslh3.png" width="500">

**Pembahasan:** Pengujian query satu baris `SELECT * FROM user_range WHERE id = 1` menggunakan `Index Scan` pada `user_range_pkey` sehingga hanya membaca satu baris yang sesuai dengan kondisi `id = 1`.

#### Query 3

<img src="images/yqslh4.png" width="500">

**Pembahasan:** Eksekusi query rentang `SELECT * FROM user_range WHERE id > 2 AND id < 6` memanfaatkan `Index Scan` dan hanya memindai tiga baris yang berada di dalam rentang tanpa membaca keseluruhan tabel.

#### Query 4

<img src="images/yqslh5.png" width="500">

**Pembahasan:** Pengujian `SELECT * FROM users WHERE user_id = 1` pada tabel yang sudah di-split menjadi empat tablet langsung mengakses satu baris target melalui `Index Scan` dengan waktu eksekusi lebih cepat yaitu `0.660 ms`.

#### Query 5

<img src="images/yqslh6.png" width="500">

**Pembahasan:** Tabel `user_hash` dibuat menggunakan `PRIMARY KEY(id HASH)` dan diisi enam data yang saat ditampilkan dengan `SELECT *` tampak tersimpan dalam urutan acak sesuai hasil pemetaan fungsi hash.

#### Query 6

<img src="images/yqslh7.png" width="500">

**Pembahasan:** Perintah `EXPLAIN (ANALYZE, DIST, COSTS OFF) SELECT * FROM user_hash` menjalankan `Seq Scan` dan memindai seluruh enam baris dari penyimpanan tabel.

#### Query 7

<img src="images/yqslh8.png" width="500">

**Pembahasan:** Query pencarian spesifik `SELECT * FROM user_hash WHERE id = 1` tetap dapat menggunakan `Index Scan` pada `user_hash_pkey` dan hanya memindai satu baris data yang dicari.

#### Query 8

<img src="images/yqslh9.png" width="500">

**Pembahasan:** Query rentang `SELECT * FROM user_hash WHERE id > 2 AND id < 6` tidak dapat memanfaatkan indeks secara terurut sehingga melakukan `Seq Scan` yang memindai seluruh enam baris lalu menyaring hasilnya menggunakan `Storage Filter`, membuktikan bahwa hash sharding tidak cocok untuk query berbasis rentang.

### 4. Shutdown YugaDB

<img src="images/shutdownyuga.png" width="500">

**Pembahasan:** Seluruh node kluster dihentikan secara berurutan dari `node3`, `node2`, hingga `node1` menggunakan perintah `yugabyted stop` dengan parameter `--base_dir` yang menunjuk ke direktori masing-masing node.

## D. Tugas

**Pembahasan:** Penugasan pada modul ini terbagi menjadi dua poin utama. Pertama, mempraktikkan serta mendokumentasikan secara rinci seluruh tahapan kerja mulai dari Langkah 0 hingga Langkah 4 dalam bentuk laporan praktikum. Kedua, menyelesaikan minimal satu program sertifikasi gratis melalui portal Yugabyte University ([https://university.yugabyte.com/](https://university.yugabyte.com/)) dan melampirkan bukti sertifikat yang telah diraih ke repositori GitHub. Karena tidak dikenakan biaya, mahasiswa diperbolehkan mengambil lebih dari satu sertifikasi.

Tautan sertifikasi yang telah diperoleh dapat diakses melalui:

git: `https://github.com/sinduoktorino/sertifikasi.git`


## E. Kesimpulan

Dari praktikum ini dapat disimpulkan bahwa YugabyteDB mendukung arsitektur basis data terdistribusi dengan replikasi antar node dan toleransi kegagalan zona untuk menjaga ketersediaan data. Pemilihan strategi sharding sangat memengaruhi efisiensi pembacaan data, di mana range sharding efektif untuk query rentang maupun pencarian berurutan dan dapat dioptimalkan lebih lanjut dengan pembagian tablet menggunakan klausa `SPLIT`, sedangkan hash sharding mendistribusikan data secara merata untuk pencarian kunci spesifik namun kurang efisien saat menjalankan query rentang karena tetap harus memindai seluruh baris.
