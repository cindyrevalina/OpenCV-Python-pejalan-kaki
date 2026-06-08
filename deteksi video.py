import cv2
import imutils

# Inisialisasi HOG
hog = cv2.HOGDescriptor()
hog.setSVMDetector(cv2.HOGDescriptor_getDefaultPeopleDetector())

# Baca video
cap = cv2.VideoCapture("video.mp4")

# Cek video berhasil dibuka
if not cap.isOpened():
    print("Video tidak ditemukan!")
    exit()

# Ambil frame pertama untuk menentukan ukuran video output
ret, frame = cap.read()

if not ret:
    print("Video tidak dapat dibaca!")
    exit()

frame = imutils.resize(frame, width=min(400, frame.shape[1]))

# Membuat file video output
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(
    "hasil_deteksi_video.mp4",
    fourcc,
    20.0,
    (frame.shape[1], frame.shape[0])
)

# Kembalikan video ke frame pertama
cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

while cap.isOpened():

    ret, image = cap.read()

    if not ret:
        break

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

    # Tampilkan jumlah deteksi
    cv2.putText(
        image,
        f"Pejalan Kaki: {len(regions)}",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2
    )

    # Simpan frame ke video output
    out.write(image)

    # Tampilkan video
    cv2.imshow("Deteksi Pejalan Kaki", image)

    if cv2.waitKey(25) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Video hasil deteksi berhasil disimpan!")
print("Nama file: hasil_deteksi_video.mp4")