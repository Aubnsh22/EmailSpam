
import os 
import cv2
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
from skimage.feature import hog, local_binary_pattern
from skimage.measure import shannon_entropy



def extract_features(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return None

    img = cv2.resize(img, (128, 128))
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # --- 1. Basic color and brightness features ---
    mean_color = img.mean()
    std_color = img.std()
    brightness = gray.mean()
    contrast = gray.std()
    sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()

    # --- 2. HSV statistics ---
    mean_hue = hsv[:, :, 0].mean()
    mean_saturation = hsv[:, :, 1].mean()
    mean_value = hsv[:, :, 2].mean()
    std_hue = hsv[:, :, 0].std()
    std_saturation = hsv[:, :, 1].std()
    std_value = hsv[:, :, 2].std()

    # --- 3. Edge and texture features ---
    edges = cv2.Canny(gray, 100, 200)
    edge_density = np.sum(edges) / edges.size

    lbp = local_binary_pattern(gray, P=8, R=1, method="uniform")
    lbp_mean = lbp.mean()
    lbp_var = lbp.var()

    entropy = shannon_entropy(gray)

    # --- 4. Frequency domain (FFT) features ---
    f = np.fft.fft2(gray)
    fshift = np.fft.fftshift(f)
    magnitude_spectrum = np.abs(fshift)
    mean_freq = magnitude_spectrum.mean()
    std_freq = magnitude_spectrum.std()

    # --- 5. Histogram of Oriented Gradients (HOG) ---
    fd, _ = hog(gray, pixels_per_cell=(16, 16), cells_per_block=(2, 2), visualize=True)
    hog_mean = fd.mean()
    hog_std = fd.std()

    # --- 6. Contour-based shape features ---
    contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    num_contours = len(contours)
    avg_area = np.mean([cv2.contourArea(c) for c in contours]) if contours else 0

    return [
        mean_color, std_color, brightness, contrast, sharpness,
        mean_hue, mean_saturation, mean_value, std_hue, std_saturation, std_value,
        edge_density, lbp_mean, lbp_var, entropy,
        mean_freq, std_freq,
        hog_mean, hog_std,
        num_contours, avg_area
    ]

def load_dataset(real_folder,ai_folder):
    X,y=[],[]
    
    for f in os.listdir(real_folder):
        features = extract_features(os.path.join(real_folder,f))
        if features is not None:
            X.append(features)
            y.append(0)
    for f in os.listdir(ai_folder):
        features = extract_features(os.path.join(ai_folder,f))
        if features is not None:

            X.append(features)
            y.append(1)
    return np.array(X),np.array(y)



X,y = load_dataset("AiVsRealPicsDetector/DATASET/RealArt/RealArt","AiVsRealPicsDetector/DATASET/AiArtData/AiArtData")

X_train, X_test , y_train,y_test = train_test_split(X,y,test_size=0.3,random_state=42)


scaler = StandardScaler()
X_train= scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

model = LogisticRegression()
model.fit(X_train,y_train)

import joblib
joblib.dump(model,"ai_vs_real_model.pkl")
joblib.dump(scaler,'scaler.pkl')

print(
    "Model Trained and saved successfully with accuracy : ",accuracy_score(y_test,model.predict(X_test))
)




