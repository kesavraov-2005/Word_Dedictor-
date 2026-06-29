The Word Detector is a real-time computer vision application developed using Python, OpenCV, and EasyOCR. It captures live video from a webcam, detects text present in the camera frame, recognizes the detected words using Optical Character Recognition (OCR), and displays the recognized text along with bounding boxes around it.

This project enables users to identify printed text instantly from books, documents, signboards, labels, or any object containing text. The detected text is displayed on the screen with its confidence score, making it useful for document digitization, text extraction, automation, and assistive technologies.

**Workflow**
--> Open the webcam using OpenCV.
--> Capture live video frames continuously.
--> Send each frame to EasyOCR for text detection.
--> Recognize the detected words from the image.
--> Draw a green bounding box around each detected word.
--> Display the recognized text above the bounding box.
--> Print the detected text and confidence score in the console.
--> Continue detection until the user presses 'q' to exit.

**Technologies Used**
--> Python – Programming language
--> OpenCV (cv2) – Webcam access and image processing
--> EasyOCR – Optical Character Recognition (OCR) engine

**Key Features**
--> Real-time text detection using a webcam.
--> Detects printed English text (can also support Tamil and other languages).
--> Displays bounding boxes around detected words.
--> Shows recognized text on the video frame.
--> Prints confidence score for each detected word.
--> Simple and easy-to-use interface.
--> Can be extended to translate detected text into another language.

**Applications**
--> Document scanning and digitization
--> Reading text from books and newspapers
--> Signboard and notice recognition
--> Number plate and label reading
--> Assistive technology for visually impaired users
--> Automatic text extraction for data processing
--> OCR-based translation systems

**Code Explanation**
--> cv2.VideoCapture(0) opens the default webcam.
--> easyocr.Reader(['en'], gpu=False) initializes the OCR model for English text.
--> reader.readtext(frame) detects and recognizes text from each video frame.
--> cv2.rectangle() draws a green rectangle around detected text.
--> cv2.putText() displays the recognized text on the video.
--> print() outputs the detected text and confidence score in the terminal.
--> cv2.imshow() shows the live video with annotations.
--> Pressing 'q' closes the application and releases the webcam.

**Expected Output**
--> The webcam opens and starts capturing live video.
--> When text appears in front of the camera:
--> A green rectangle is drawn around the text.
--> The recognized word is displayed above the rectangle.
--> The confidence score is printed in the console.
--> The application continues running until 'q' is pressed.
