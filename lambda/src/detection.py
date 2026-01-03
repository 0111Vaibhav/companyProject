import cv2

def detect_faces(preprocessed_image, cascade_path:str):
    face_cascade = cv2.CascadeClassifier(cascade_path)
    faces = face_cascade.detectMultiScale(
        preprocessed_image, 
        scaleFactor=1.1, 
        minNeighbors=5,
        minSize=(30, 30)
    )

    return faces