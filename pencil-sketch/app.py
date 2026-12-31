import io

import cv2
import numpy as np
import streamlit as st
from PIL import Image, ImageOps


def pencil_sketch(photo, softness=21):
    """Divides the grey photo by a blurred copy of itself, so only the edges stay."""
    grey = cv2.cvtColor(np.array(photo), cv2.COLOR_RGB2GRAY)
    blurred = cv2.GaussianBlur(cv2.bitwise_not(grey), (softness, softness), 0)
    return cv2.divide(grey, 255 - blurred, scale=256)


st.set_page_config(page_title="Pencil Sketch", page_icon="✏️", layout="wide")
st.title("Pencil Sketch")
st.write("Upload a photo and get it back as a pencil drawing.")

file = st.file_uploader("Your photo", type=["jpg", "jpeg", "png"])
softness = st.slider("How soft the lines are", 5, 61, 21, step=2)

if file:
    photo = ImageOps.exif_transpose(Image.open(file)).convert("RGB")
    sketch = pencil_sketch(photo, softness)

    left, right = st.columns(2)
    left.image(photo, caption="Your photo")
    right.image(sketch, caption="The sketch")

    out = io.BytesIO()
    Image.fromarray(sketch).save(out, format="PNG")
    st.download_button("Download the sketch", out.getvalue(), file_name="sketch.png", mime="image/png")
st.sidebar.caption("Made by [Muhammad Ibrahim Qasmi](https://ibrahimqasmi.com)")
