import streamlit as st
from tensorflow.keras.models import load_model
import numpy as np
from PIL import Image

model = load_model('model.h5')

st.title("Image Classification using CNN")

uploaded_file = st.file_uploader("Upload an image")

if uploaded_file is not None:
    img = Image.open(uploaded_file).resize((64,64))
    st.image(img, caption="Uploaded Image")

    img = np.array(img)/255.0
    img = img.reshape(1,64,64,3)

    prediction = model.predict(img)

    st.write("Prediction:", prediction)