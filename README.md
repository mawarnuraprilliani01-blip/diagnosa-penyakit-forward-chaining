# Sistem Pakar Diagnosa Penyakit Ringan (Forward Chaining)

Aplikasi Sistem Pakar sederhana berbasis Artificial Intelligence (AI) yang menerapkan metode Forward Chaining untuk membantu melakukan diagnosa awal penyakit ringan berdasarkan gejala yang dipilih oleh pengguna.

Catatan: Aplikasi ini dibuat untuk keperluan edukasi dan tugas UAS, bukan sebagai pengganti diagnosis dokter atau tenaga medis profesional.

---

## Tujuan Aplikasi
Aplikasi ini bertujuan untuk menerapkan konsep Sistem Pakar dalam pemrograman Python, khususnya penggunaan metode Forward Chaining, serta memahami proses pengambilan keputusan berbasis aturan IF–THEN.

---

## Fitur Aplikasi
- Input gejala melalui pertanyaan ya/tidak (y/n)
- Proses inferensi menggunakan metode Forward Chaining
- Dapat menghasilkan lebih dari satu kemungkinan diagnosis
- Menampilkan rule (aturan) yang aktif
- Memberikan saran umum sesuai gejala
- Basis pengetahuan mengacu pada sumber tepercaya:
  WHO, CDC, NHS, dan Kementerian Kesehatan Republik Indonesia

---

## Metode Forward Chaining
Forward Chaining adalah metode penalaran berbasis data (data-driven). Proses dimulai dari fakta awal berupa gejala yang dipilih oleh pengguna. Fakta tersebut kemudian dicocokkan dengan aturan IF–THEN. Jika kondisi suatu aturan terpenuhi, maka kesimpulan baru akan ditambahkan sebagai fakta, dan proses ini akan terus berjalan hingga tidak ada aturan lain yang dapat dijalankan.

---

## Teknologi yang Digunakan
- Bahasa pemrograman Python 3.x
- Terminal / Command Prompt / PowerShell
- Visual Studio Code (opsional)

---

## Cara Menjalankan Program

1. Pastikan Python sudah terinstall di komputer.
   Cek dengan perintah:
   python --version

2. Buka folder project menggunakan terminal atau Visual Studio Code.

3. Jalankan program dengan perintah:
   python main.py

4. Program akan menampilkan beberapa pertanyaan terkait gejala.
   Jawab pertanyaan dengan:
   y / ya → jika mengalami gejala
   n / tidak → jika tidak mengalami gejala

5. Setelah semua pertanyaan dijawab, sistem akan menampilkan hasil diagnosa, rule yang aktif, serta saran umum.

---

## Contoh Output Program
HASIL DIAGNOSA
- Gangguan Saluran Pernapasan Ringan
- Kelelahan atau Penurunan Kondisi Tubuh

Rule yang aktif: R1, R3

Saran:
- Istirahat yang cukup
- Minum air putih hangat
- Gunakan pakaian hangat jika pilek
- Hindari minuman dingin saat batuk

Catatan: Sistem ini hanya untuk edukasi.

---

## Disclaimer
Hasil diagnosa bersifat perkiraan awal dan tidak menggantikan pemeriksaan medis. Jika gejala semakin parah, berlangsung lebih dari tiga hari, atau disertai demam tinggi dan sesak napas, segera periksa ke dokter atau fasilitas kesehatan terdekat.

---

## Penutup
Proyek ini dibuat sebagai bagian dari tugas Ujian Akhir Semester (UAS) pada mata kuliah Artificial Intelligence / Sistem Pakar. Aplikasi ini diharapkan dapat membantu memahami konsep dasar sistem pakar dan metode Forward Chaining.

Terima kasih.
