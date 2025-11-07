import joblib
import cv2
import numpy as np
from skimage.feature import hog, local_binary_pattern
from skimage.measure import shannon_entropy
from features import extract_features



model = joblib.load("ai_vs_real_model.pkl")
scaler = joblib.load("scaler.pkl")


image = "test_images/image2.jpeg"
image_features = extract_features(image)


if image_features is not None:
    image_features = scaler.transform([image_features])
    response = model.predict(image_features)
    print(f'The Image is {"Real" if response == 0 else "AI Generated"}')
