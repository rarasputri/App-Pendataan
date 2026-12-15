# Aplikasi Pendataan Alumni dan Lowongan Kerja

## 1. Deskripsi Aplikasi

Aplikasi Pendataan Alumni dan Lowongan Kerja merupakan aplikasi berbasis console yang dibuat menggunakan bahasa pemrograman Python dengan konsep Object-Oriented Programming (OOP).

Aplikasi ini bertujuan untuk membantu proses pendataan alumni serta menyediakan informasi lowongan pekerjaan agar data alumni dan informasi pekerjaan dapat dikelola dengan lebih mudah.

Aplikasi ini menggunakan struktur data dictionary untuk menyimpan data selama program berjalan.

## 2. Tujuan Aplikasi

1. Mempermudah pengelolaan data alumni.
2. Memudahkan pencarian informasi alumni.
3. Menyediakan informasi lowongan pekerjaan.
4. Menerapkan konsep OOP dalam pembuatan aplikasi Python.
5. Menerapkan kerja sama pengembangan program menggunakan Git dan GitHub.

## 3. Fitur Aplikasi

### A. Pengelolaan Data Alumni
- Menambahkan data alumni.
- Menampilkan seluruh data alumni.
- Mencari alumni berdasarkan NIM atau nama.
- Mengubah data alumni.
- Menghapus data alumni.

### B. Pengelolaan Lowongan Pekerjaan
- Menambahkan informasi lowongan pekerjaan.
- Menampilkan daftar lowongan pekerjaan.
- Mencari informasi lowongan pekerjaan.

## 4. Struktur File

```text
App-Pendataan/
│
├── main.py
├── model.py
├── manajemen_data.py
├── menu.py
└── README.md
```

Keterangan:

| File | Fungsi |
|---|---|
| `main.py` | Menjalankan aplikasi utama. |
| `model.py` | Menyimpan class Alumni dan Lowongan. |
| `manajemen_data.py` | Mengelola data alumni dan lowongan pekerjaan. |
| `menu.py` | Menampilkan menu dan menghubungkan pilihan pengguna dengan fitur aplikasi. |
| `README.md` | Dokumentasi aplikasi. |

## 5. Teknologi yang Digunakan

- Python
- Object-Oriented Programming (OOP)
- Dictionary
- Git
- GitHub
- Visual Studio Code

## 6. Cara Instalasi dan Menjalankan Aplikasi

### Persyaratan
- Python sudah terinstal di komputer.
- Git sudah terinstal.
- Repository project sudah di-clone.

### Langkah Instalasi

1. Clone repository:

```bash
git clone https://github.com/rarasputri/App-Pendataan.git
```

2. Masuk ke folder project:

```bash
cd App-Pendataan
```

3. Jalankan aplikasi:

```bash
python main.py
```


## 7. Anggota Kelompok dan Pembagian Tugas

| No. | Anggota | Tugas |
|---|---|---|
| 1 | Raras | Leader, integrasi program, dan pembuatan `main.py`. |
| 2 | Prajadipta | Pembuatan class pada `model.py`. |
| 3 | Dea | Pengelolaan data pada `manajemen_data.py`. |
| 4 | Prajadipta | Pembuatan menu aplikasi pada `menu.py`. |

## 8. Pengembangan dengan GitHub

Pengembangan aplikasi dilakukan secara berkelompok menggunakan Git dan GitHub dengan tahapan:

1. Clone repository.
2. Membuat branch sesuai pembagian tugas.
3. Mengembangkan fitur masing-masing.
4. Melakukan commit terhadap perubahan.
5. Push branch ke GitHub.
6. Membuat Pull Request.
7. Melakukan code review.
8. Menggabungkan perubahan melalui merge ke branch `main`.

## 9. Penyimpanan Data

Aplikasi menggunakan dictionary Python untuk menyimpan data alumni dan lowongan pekerjaan selama program berjalan. Data tidak disimpan secara permanen ke database atau file eksternal.
