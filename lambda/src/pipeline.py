import cv2
from src.preprocessing import preprocess_image
from src.detection import detect_faces

def run_pipeline(image_path:str, cascade_path:str, output_path:str):
    # Preprocess the image
    original, preprocessed = preprocess_image(image_path)
    
    # Detect faces in the preprocessed image
    faces = detect_faces(preprocessed, cascade_path)
    
    face_data = []
    
    for (x, y, w, h) in faces:
        cv2.rectangle(original, (x, y), (x+w, y+h), (0, 255, 0), 2)
        face_data.append({
            "x": int(x),
            "y": int(y),
            "width": int(w),
            "height": int(h)
        })
    
    cv2.imwrite(output_path, original)
    
    return {
        "faces_detected": len(face_data),
        "output_image": output_path,
        "face_data": face_data
    }
    