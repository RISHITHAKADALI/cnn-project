import streamlit as st
from PIL import Image
import numpy as np

st.title("Image Classification using CNN")

st.write("This is a simple demo of image classification using deep learning concepts.")

uploaded_file = st.file_uploader("Upload an image", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    img = Image.open(uploaded_file)
    st.image(img, caption="Uploaded Image", use_column_width=True)

    # Dummy prediction (since no model)
    st.write("Prediction: Cat 🐱 (Demo Output)")