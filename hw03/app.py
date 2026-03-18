import streamlit as st
from PIL import Image
from src.face_utils import detect_faces

st.set_page_config(page_title="Face Detection System", layout="wide")

st.title("Face Detection Web App")
st.write("Upload an image and the system will detect faces automatically.")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image, width=400)

    with st.spinner("Detecting faces..."):
        result_image, results = detect_faces(image)

    with col2:
        st.subheader("Detection Result")
        st.image(result_image, width=400)

    st.subheader("Details")
    st.write(f"Number of faces detected: {len(results)}")

    if len(results) == 0:
        st.info("No faces detected.")
    else:
        for idx, item in enumerate(results, start=1):
            loc = item["location"]
            st.write(
                f"Face {idx}: "
                f"(top={loc['top']}, right={loc['right']}, "
                f"bottom={loc['bottom']}, left={loc['left']})"
            )
else:
    st.info("Please upload an image first.")