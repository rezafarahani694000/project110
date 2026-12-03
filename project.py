
import cv2


face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)


img = cv2.imread('pic1.jpg')

if img is None:
    print("تصویر ورودی پیدا نشد!")
    exit()


gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)


faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=4
)


for (x, y, w, h) in faces:
    cv2.rectangle(img, (x, y), (x+w, y+h), (0, 255, 0), 3)


cv2.imwrite('face_detected.png', img)

print("تعداد چهره‌های شناسایی شده:", len(faces))
print("تصویر خروجی ذخیره شد: face_detected.png")


cv2.imshow('face_detected', img)
cv2.waitKey(0)
cv2.destroyAllWindows()
