import numpy as np
import streamlit as st
from PIL import Image

from model_utils import MODEL_PATH, load_model, predict_line_count, prepare_gray_array

st.title("📏 Licznik Linii AI ")


@st.cache_resource
def get_model():
    return load_model(MODEL_PATH)


model, device = get_model()

if model is None:
    st.error("Brak pliku model_linii.pth — uruchom najpierw train.py!")
else:
    upload = st.file_uploader("Wgraj zdjęcie z grubymi liniami (2-5px)", type=["png", "jpg"])

    if upload is not None:
        image = Image.open(upload).convert("L")
        img_array = prepare_gray_array(np.array(image))

        st.image(img_array, caption="Obraz po przetworzeniu (320×240)", use_container_width=True)

        prediction = predict_line_count(model, img_array, device)

        st.metric("Liczba linii (AI)", f"{prediction:.2f}")
        st.metric("Wynik zaokrąglony", round(prediction))
