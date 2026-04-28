import cv2
import streamlit as st
img = cv2.imread("images.jpeg")

st.write("Original Image")
st.image(img)

st.write("Resize Image Now")
Height = st.slider("Select the Height",100,500)
Width = st.slider("Select the Width",100,500)

img1 = cv2.resize(img,(Height,Width))
st.write("Resized Image")
st.image(img1)

# Scales for brightness,saturation and filter etc... and create a download button, and download it.

