import streamlit as st
import numpy as np
from PIL import Image
import pickle
import json
import cv2
import joblib

# Load model
model = joblib.load("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\image dectection\\server\\artifacts\\saved_image_model.pkl")

# with open("saved_image_model.pkl", "rb") as f:
#     model = pickle.load(f)

# Load class labels
with open("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\image dectection\\server\\artifacts\\class_dictionary.json", "r") as f:
    class_dict = json.load(f)
inv_class_dict = {v: k for k, v in class_dict.items()}

# Streamlit UI
st.set_page_config(page_title="Image Classifier", layout="centered")
st.title("📸 Image Classifier (64x64 Grayscale + Scikit-learn Pipeline)")

upload_method = st.radio("Select Input Method", ["Upload Image", "Use Camera"])

uploaded_file = None
if upload_method == "Upload Image":
    uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
else:
    uploaded_file = st.camera_input("Take a picture")

if uploaded_file:
    image = Image.open(uploaded_file).convert("RGB")
    img_np = np.array(image)

    # Use OpenCV-style preprocessing
    img_resized = cv2.resize(img_np, (64, 64))
    gray = cv2.cvtColor(img_resized, cv2.COLOR_RGB2GRAY)
    flat = gray.flatten().reshape(1, -1)

    # Predict
    predicted = model.predict(flat)[0]
    class_name = inv_class_dict[predicted]

    st.image(image, caption="Uploaded Image", use_column_width=True)
    st.success(f"🎯 Predicted Class: **{class_name}**")


'''
import streamlit as st
import numpy as np
from PIL import Image
import pickle
import json
import joblib

# Load model
# with open("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\image dectection\\server\\artifacts\\saved_image_model.pkl", "rb") as f:
#     model = pickle.load(f)

# Load class dictionary
with open("C:\\Users\\BKJST\\Desktop\\python\\Machine learning\\Project\\Basic project\\image dectection\\server\\artifacts\\class_dictionary.json", "r") as f:
    class_dict = json.load(f)
inv_class_dict = {v: k for k, v in class_dict.items()}

# Streamlit UI
st.set_page_config(page_title="Image Classifier", layout="centered")
st.title("📸 Image Classifier (64x64 Grayscale)")

upload_method = st.radio("Select Image Input Method:", ("Upload from File", "Use Camera"))

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"]) if upload_method == "Upload from File" else st.camera_input("Take a picture")

if uploaded_file:
    image = Image.open(uploaded_file).convert("L").resize((64, 64))  # Grayscale & resize to 64x64
    st.image(image, caption="Uploaded Image", use_column_width=False, width=224)

    image_np = np.array(image).flatten().reshape(1, -1)  # shape = (1, 4096)

    predicted = model.predict(image_np)[0]
    class_name = inv_class_dict[predicted]

    st.success(f"🎯 Predicted Class: **{class_name}**")

'''