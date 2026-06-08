import cv2
import imutils

# Inisialisasi HOG Descriptor
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Membaca gambar
image = cv2.imread("gambar.jpg")

# Cek apakah gambar berhasil dibaca
if image is None:
    print("Gambar tidak ditemukan!")
    exit()

# Resize gambar
image = imutils.resize(
    image,
    width=min(400, image.shape[1])
)

# Deteksi pejalan kaki
(regions, _) = hog.detectMultiScale(
    image,
    winStride=(4, 4),
    padding=(4, 4),
    scale=1.05
)

# Gambar kotak deteksi
for (x, y, w, h) in regions:
    cv2.rectangle(
        image,
        (x, y),
        (x + w, y + h),
        (0, 0, 255),
        2
    )

# Simpan hasil deteksi
cv2.imwrite("hasil_deteksi_gambar.jpg", image)

# Tampilkan jumlah pejalan kaki
print("Jumlah pejalan kaki terdeteksi:", len(regions))
print("Hasil disimpan sebagai: hasil_deteksi_gambar.jpg")

# Tampilkan hasil
cv2.imshow("Deteksi Pejalan Kaki", image)
cv2.waitKey(0)
cv2.destroyAllWindows()