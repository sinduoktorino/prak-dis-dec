```text
Nim     : 255410033
Nama    : Mohamad Sindu Oktorino
```

## Tujuan Praktikum

Praktikum ini bertujuan untuk memahami penerapan arsitektur microservices pada sistem terdistribusi menggunakan GraphQL dan gRPC sebagai mekanisme komunikasi antara sisi client dan server, sekaligus mempraktikkan integrasi keduanya dengan basis data SQLite menggunakan Python.

## Dasar Teori

Dalam arsitektur microservices, sisi frontend berinteraksi dengan backend melalui layanan (services) yang dapat dibangun menggunakan REST API, GraphQL, maupun gRPC. GraphQL merupakan spesifikasi bahasa query untuk API di sisi server yang memungkinkan client meminta field data secara spesifik melalui satu endpoint, dan pada Python dapat diimplementasikan menggunakan pustaka Strawberry serta gql. Sementara itu, gRPC (gRPC Remote Procedure Calls) adalah mekanisme komunikasi antar node berbasis Protocol Buffers sebagai format serialisasi data yang terdefinisi pada file `.proto` dan dikompilasi menjadi stub untuk menyamakan kontrak antara server dan client.

## Praktik

### 0. Struktur Direktori File

#### Struktur Direktori Praktikum

```text
09/
└── src/
    ├── graphql/
    │   ├── client/
    │   │   ├── .venv/
    │   │   ├── .python-version
    │   │   ├── requirements.txt
    │   │   ├── graphql-client.py
    │   │   └── tugas-graphql-client.py
    │   └── server/
    │       ├── .venv/
    │       ├── .python-version
    │       ├── requirements.txt
    │       ├── departemen-sdm.db
    │       ├── inventaris.db
    │       ├── graphql-server.py
    │       └── tugas-graphql-server.py
    └── grpc/
        ├── client/
        │   ├── .venv/
        │   ├── .python-version
        │   ├── requirements.txt
        │   ├── service.proto
        │   ├── service_pb2.py
        │   ├── service_pb2_grpc.py
        │   ├── client.py
        │   ├── tugas.proto
        │   ├── tugas_pb2.py
        │   ├── tugas_pb2_grpc.py
        │   └── tugas-client.py
        └── server/
            ├── .venv/
            ├── .python-version
            ├── requirements.txt
            ├── departemen-sdm.db
            ├── inventaris.db
            ├── service.proto
            ├── service_pb2.py
            ├── service_pb2_grpc.py
            ├── server.py
            ├── tugas.proto
            ├── tugas_pb2.py
            ├── tugas_pb2_grpc.py
            └── tugas-server.py
```

### 1. GraphQL Server

<img src="images/graphqlserver.png" width="700">

**Pembahasan:** Kode `graphql-server.py` membangun endpoint GraphQL menggunakan pustaka Strawberry dan SQLModel yang terhubung ke basis data `departemen-sdm.db`. Model `Sdm` didekorasi dengan `@strawberry.type` untuk merepresentasikan tabel berisi kolom `id`, `npp`, dan `nama`, kemudian fungsi `get_sdms()` menjalankan perintah `select(Sdm)` dan diekspos melalui class `Query` pada field `sdms`.

#### Tes GitBash

<img src="images/strawberry.png" width="700">

**Pembahasan:** Perintah `strawberry dev graphql-server` dijalankan melalui terminal Git Bash untuk mengaktifkan server pengembangan GraphQL secara lokal sehingga layanan dapat diakses pada alamat `http://0.0.0.0:8000/graphql`.

#### Tes Web Strawberry 1

<img src="images/strawberryql.png" width="700">

**Pembahasan:** Tampilan awal antarmuka Strawberry GraphiQL Explorer pada browser melalui alamat `http://localhost:8000/graphql` menampilkan editor di sisi kiri untuk menuliskan query dan panel hasil di sisi kanan.

#### Tes Web Strawberry 2

<img src="images/tessql.png" width="700">

**Pembahasan:** Pengujian dilakukan dengan menjalankan query `{ sdms { id npp nama } }` pada GraphiQL dan server berhasil mengembalikan tiga data karyawan dari tabel `Sdm` dalam format JSON.

### 1.2. GraphQL Client

<img src="images/grahqlclient.png" width="700">

**Pembahasan:** Kode `graphql-client.py` mengimplementasikan GraphQL client secara asinkron menggunakan pustaka `gql`, `AIOHTTPTransport`, dan `asyncio` untuk terhubung ke endpoint `http://localhost:8000/graphql` serta mengeksekusi query `getSdms` guna mengambil seluruh data `id`, `npp`, dan `nama`.

#### Tes Graph client

<img src="images/graphqlclient.png" width="700">

**Pembahasan:** Menjalankan `python graphql-client.py` melalui terminal menghasilkan output dictionary Python berisi daftar tiga data karyawan yang diambil langsung dari GraphQL server.

### 2. gRPC

<img src="images/proto.png" width="700">

**Pembahasan:** File `service.proto` menggunakan sintaks `proto3` pada paket `mydb` untuk mendefinisikan kontrak komunikasi gRPC berupa pesan permintaan `SdmRequest` berisi `id`, pesan balasan `SdmResponse` berisi `id`, `npp`, dan `nama`, serta layanan `SdmService` dengan prosedur `GetSdm`.

### 2.1. gRPC Server

<img src="images/serverpy.png" width="700">

**Pembahasan:** Kode `server.py` mengimpor stub hasil kompilasi `service_pb2` dan `service_pb2_grpc`, lalu mengimplementasikan `SdmServiceServicer.GetSdm` untuk mencari data karyawan berdasarkan `id` di `departemen-sdm.db`. Apabila data tidak ditemukan server menetapkan kode status `NOT_FOUND` beserta pesan `"User not found"`, dan layanan dijalankan pada port `50051`.

#### Tes gRPC

<img src="images/server.png" width="700">

**Pembahasan:** Setelah mengaktifkan virtual environment pada direktori server gRPC, perintah `python server.py` dijalankan dan menampilkan pesan bahwa server aktif mendengarkan permintaan pada port `50051`.

### 2.2. gRPC Client

<img src="images/clientgrc.png" width="700">

**Pembahasan:** Kode `client.py` membuka saluran komunikasi tidak terenkripsi ke `localhost:50051` menggunakan `SdmServiceStub`, kemudian mengirimkan dua permintaan pengujian yaitu `id=1` yang datanya tersedia dan `id=10000` untuk menguji penanganan error `grpc.RpcError`.

#### Tes gRPC

<img src="images/tesgrpc.png" width="700">

**Pembahasan:** Eksekusi `python client.py` berhasil menampilkan `Sdm Name: Karyawan 1` untuk permintaan pertama dan menangkap pesan `Error: StatusCode.NOT_FOUND User not found` pada permintaan kedua karena data dengan `id=10000` tidak ada.

## Tugas

### 1. GraphQL

<img src="images/codetugas1.png" width="700">

**Pembahasan:** Kode `tugas-graphql-server.py` membuat endpoint GraphQL menggunakan Strawberry dan SQLModel untuk tabel `Barang` pada basis data `inventaris.db` dengan kolom `id` sebagai primary key, `kode`, `nama`, `tersedia` bertipe boolean, dan `harga` bertipe float, yang seluruh datanya disediakan melalui field query `semua_barang`.

#### 1.2. Tes Strawberry

<img src="images/tugasserverstraw.png" width="700">

**Pembahasan:** Perintah `strawberry dev tugas-graphql-server` dijalankan di terminal pada direktori server GraphQL sehingga layanan endpoint untuk tabel inventaris barang aktif di `http://0.0.0.0:8000/graphql`.

#### 1.3. Tes Web Server

<img src="images/strawberryql.png" width="700">

**Pembahasan:** Antarmuka Strawberry GraphiQL dibuka melalui browser pada alamat `localhost:8000/graphql` untuk memastikan server siap menerima dan memvalidasi query terhadap skema data barang.

#### 1.4. Tes Web Server

<img src="images/tugas1.png" width="700">

**Pembahasan:** Pengujian query `{ semuaBarang { id kode nama tersedia harga } }` pada GraphiQL berhasil menampilkan seluruh data barang dari `inventaris.db` dalam format JSON sesuai tipe data masing-masing kolom.

### 2. Tugas gRPC

<img src="images/codetugas2.png" width="700">

**Pembahasan:** Kode `tugas-server.py` mengimplementasikan server gRPC menggunakan stub hasil kompilasi `tugas.proto` (`tugas_pb2` dan `tugas_pb2_grpc`) untuk melayani permintaan `GetBarang` berdasarkan `id` dari basis data `inventaris.db` pada port `50051` serta mengembalikan status `NOT_FOUND` jika data tidak ditemukan.

#### 2.1. Tes Server gRPC

<img src="images/tugasgrpc.png" width="700">

**Pembahasan:** Menjalankan `python tugas-server.py` melalui terminal menghasilkan pesan `gRPC Server Barang started. Listening on port 50051...` sebagai tanda bahwa server gRPC inventaris telah siap menerima permintaan dari client.

#### 2.2. gRPC Client

<img src="images/tugasgraphql.png" width="700">

**Pembahasan:** Kode `tugas-client.py` membuat channel ke `localhost:50051` menggunakan `BarangServiceStub` dan mengirimkan `BarangRequest(id=1)` ke server untuk mengambil satu data barang lengkap dengan seluruh atributnya.

#### 2.3. Tes gRPC Client

<img src="images/tugasgrpc1.png" width="700">

**Pembahasan:** Hasil eksekusi `python tugas-client.py` di terminal menampilkan seluruh field data barang dengan `id=1`, yaitu kode `BRG001`, nama `Laptop Dell 5480`, status tersedia `True`, dan harga `7500000.50`.

## Kesimpulan

Dari praktikum yang telah dilakukan, arsitektur microservices dapat diimplementasikan dengan efektif menggunakan GraphQL maupun gRPC sesuai kebutuhan komunikasi antara client dan server. GraphQL dengan pustaka Strawberry dan `gql` memudahkan pengambilan data dari SQLite secara fleksibel karena client dapat menentukan field yang dibutuhkan melalui satu endpoint, sedangkan gRPC dengan Protocol Buffers dan file `.proto` menjamin kontrak data yang terstruktur serta komunikasi berkinerja tinggi antara server dan client menggunakan stub yang identik. Kedua pendekatan tersebut berhasil diterapkan pada studi kasus tabel `Sdm` (`departemen-sdm.db`) dan tabel `Barang` (`inventaris.db`) dengan hasil pengujian yang berjalan sesuai rancangan.
