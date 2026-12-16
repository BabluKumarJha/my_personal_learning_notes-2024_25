import streamlit as st
import pandas as pd
import numpy as np
import torch
import matplotlib.pyplot as plt


# st.title("This first camera app")
# import streamlit as st
#
# enable = st.checkbox("Enable camera")
# picture = st.camera_input("Take a picture", disabled=not enable)
#
# if picture:
#     st.image(picture)


from PIL import Image

# Capture image from camera
image = st.camera_input("Take a picture")

if image:
    # Convert image to PIL format
    img = Image.open(image)

    # Save the image
    img.save(f"C:\\Users\\BKJST\\Desktop\\python\\PythonProject\\capture{np.random.randint(0,100)}.png")
    plt.imshow(img)
    plt.show()

    st.success("Image saved successfully!")