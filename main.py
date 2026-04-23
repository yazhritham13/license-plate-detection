import cv2
import pytesseract

# path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

cascade = cv2.CascadeClassifier("haarcascade_russian_plate_number.xml")

def extract_num():

    img = cv2.imread("car_img.png")

    if img is None:
        print("❌ car_img.png NOT FOUND")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    plates = cascade.detectMultiScale(gray, 1.1, 4)

    if len(plates) == 0:
        print("❌ No number plate detected")
        return

    for (x, y, w, h) in plates:

        plate = img[y:y+h, x:x+w]

        text = pytesseract.image_to_string(plate)
        text = ''.join(e for e in text if e.isalnum())

        cv2.rectangle(img, (x,y), (x+w,y+h), (0,0,255), 2)
        cv2.putText(img, text, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255,255,255), 2)

        print("Detected:", text)

    cv2.imshow("Result", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

extract_num()