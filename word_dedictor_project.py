import cv2
import easyocr

# Initialize OCR Reader
# For English only
reader = easyocr.Reader(['en'], gpu=False)

# To detect both English and Tamil use:
# reader = easyocr.Reader(['en', 'ta'], gpu=False)

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Detect text
    results = reader.readtext(frame)

    # Draw boxes and display detected text
    for result in results:
        bbox, text, confidence = result

        # Coordinates
        top_left = tuple(map(int, bbox[0]))
        bottom_right = tuple(map(int, bbox[2]))

        # Draw rectangle
        cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)

        # Display detected text
        cv2.putText(frame,
                    text,
                    (top_left[0], top_left[1]-10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 0, 0),
                    2)

        print(f"Detected: {text} | Confidence: {confidence:.2f}")

    cv2.imshow("Word Detector", frame)

    # Press q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()