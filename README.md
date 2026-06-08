# Deteksi Pejalan Kaki Menggunakan OpenCV-Python

## Identitas

**Nama:** Cindy Revalina Simanullang
**Mata Kuliah:** Pengolahan Citra Digital
**Topik:** Deteksi Pejalan Kaki (Pedestrian Detection) Menggunakan OpenCV-Python

---

# Deskripsi Proyek

Proyek ini bertujuan untuk mendeteksi keberadaan pejalan kaki pada gambar dan video menggunakan pustaka OpenCV-Python. Sistem memanfaatkan metode Histogram of Oriented Gradients (HOG) dan Support Vector Machine (SVM) yang telah tersedia pada OpenCV untuk mengenali objek manusia secara otomatis.

Program akan melakukan proses deteksi terhadap gambar maupun video, kemudian menampilkan kotak pembatas (bounding box) pada setiap pejalan kaki yang berhasil dikenali.

---

# Tujuan

1. Memahami konsep deteksi objek pada citra digital.
2. Mengimplementasikan OpenCV dalam deteksi pejalan kaki.
3. Menggunakan metode HOG dan SVM untuk pengenalan manusia.
4. Menampilkan hasil deteksi dalam bentuk gambar dan video.

---

# Dasar Teori

## OpenCV

OpenCV (Open Source Computer Vision Library) merupakan pustaka sumber terbuka yang digunakan untuk pengolahan citra dan computer vision. OpenCV mendukung berbagai bahasa pemrograman seperti Python, C++, dan Java.

OpenCV menyediakan berbagai fungsi untuk deteksi objek, pengenalan wajah, pelacakan objek, segmentasi citra, dan pengolahan video.

---

## Histogram of Oriented Gradients (HOG)

Histogram of Oriented Gradients (HOG) adalah metode ekstraksi fitur yang digunakan untuk mendeteksi bentuk dan struktur objek pada gambar.

Prinsip kerja HOG:

1. Menghitung gradien setiap piksel.
2. Menentukan arah perubahan intensitas.
3. Membentuk histogram orientasi gradien.
4. Menggunakan histogram sebagai fitur objek.

Metode ini sangat efektif untuk mendeteksi bentuk tubuh manusia.

---

## Support Vector Machine (SVM)

Support Vector Machine (SVM) adalah algoritma machine learning yang digunakan untuk klasifikasi data.

Pada OpenCV tersedia model HOG + SVM yang telah dilatih sebelumnya untuk mengenali manusia sehingga tidak perlu melakukan proses training secara manual.

---

# Library yang Digunakan

* OpenCV
* Imutils
* NumPy

Instalasi:

```bash
pip install opencv-python
pip install imutils
```

---

# Struktur Folder

```text
chapter15_tugas pengolah citra 
│
├── pejalan_kaki.py
├── deteksi_video.py
├── gambar.jpg
├── video.mp4
├── hasil_deteksi_gambar.jpg
├── hasil_deteksi_video.mp4
└── README.md
```

---

# Program Deteksi Gambar

Program membaca file gambar, melakukan proses deteksi manusia menggunakan HOG + SVM, kemudian menampilkan kotak merah pada setiap objek manusia yang terdeteksi.

Output:

* Menampilkan jumlah pejalan kaki.
* Menyimpan hasil deteksi ke file gambar.
* Menampilkan gambar hasil deteksi.

---

# Program Deteksi Video

Program membaca video secara frame-by-frame kemudian melakukan deteksi manusia pada setiap frame.

Output:

* Menampilkan video hasil deteksi.
* Menampilkan jumlah pejalan kaki.
* Menyimpan hasil deteksi menjadi video baru.

---

# Hasil Pengujian

## Deteksi Pada Gambar

Input:

* gambar.jpg

Output:

* hasil_deteksi_gambar.jpg

Hasil:
Program berhasil mendeteksi pejalan kaki dan menampilkan kotak merah pada objek yang dikenali sebagai manusia.

---

## Deteksi Pada Video

Input:

* video.mp4

Output:

* hasil_deteksi_video.mp4

Hasil:
Program berhasil mendeteksi pejalan kaki pada setiap frame video dan menyimpan hasilnya ke video baru.

---

# Kelebihan Sistem

1. Implementasi sederhana dan mudah digunakan.
2. Tidak memerlukan proses training model.
3. Dapat digunakan pada gambar maupun video.
4. Akurasi cukup baik untuk objek manusia yang terlihat jelas.

---

# Kekurangan Sistem

1. Akurasi menurun pada kondisi pencahayaan buruk.
2. Sulit mendeteksi manusia yang tertutup sebagian.
3. Kurang optimal untuk objek yang sangat kecil.
4. Kecepatan pemrosesan bergantung pada spesifikasi komputer.

---

# Kesimpulan

Berdasarkan hasil pengujian, metode HOG dan SVM yang tersedia pada OpenCV mampu mendeteksi pejalan kaki pada gambar dan video dengan baik. Sistem berhasil memberikan bounding box pada objek manusia yang terdeteksi dan menyimpan hasil deteksi ke dalam file gambar maupun video.

Implementasi ini menunjukkan bahwa OpenCV dapat digunakan sebagai solusi sederhana untuk membangun aplikasi deteksi objek berbasis computer vision.
