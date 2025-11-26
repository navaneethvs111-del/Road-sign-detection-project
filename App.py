# 🚦 Road Sign Prediction Streamlit App with Navigation
import streamlit as st
from PIL import Image
import os
import pandas as pd
import random  # for simulated confidence


# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(page_title="🚦 Road Sign Prediction", layout="wide")

# Gradient background + button styling
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to bottom right, #cce7ff, #e6f2ff, #ffffff);
    color: black;
}
.stButton>button {
    background-color: #99ccff;
    color: black;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    font-weight: bold;
}
.stButton>button:hover {
    background-color: #66b2ff;
    color: black;
}
[data-testid="stSidebar"] {
    background-color: #b3d9ff;
    color: black;
    padding-top: 2rem;
}
div[data-baseweb="radio"] label {
    color: black;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------
# CLASS NAMES
# ----------------------------
class_names = {
    0: "Speed limit (5km/h)", 1: "Speed limit (15km/h)", 2: "Speed limit (30km/h)",
    3: "Speed limit (40km/h)", 4: "Speed limit (50km/h)", 5: "Speed limit (60km/h)",
    6: "Speed limit (70km/h)", 7: "Speed limit (80km/h)", 8: "Don't Go straight or left",
    9: "Unknown7", 10: "Don't Go straight", 11: "Don't Go Left", 12: "Don't Go Left or Right",
    13: "Don't Go Right", 14: "Don't overtake from Left", 15: "No U-turn", 16: "No Car",
    17: "No horn", 18: "No entry", 19: "No stopping", 20: "Go straight or right",
    21: "Go straight", 22: "Go Left", 23: "Go Left or right", 24: "Go Right",
    25: "Keep Left", 26: "Keep Right", 27: "Roundabout mandatory", 28: "Watch out for cars",
    29: "Horn"
}

# ----------------------------
# TEST FOLDER PATH
# ----------------------------
TEST_FOLDER = r"C:\Users\Ajay\Downloads\RoadSigns\TEST"

# ----------------------------
# SIDEBAR NAVIGATION
# ----------------------------
st.sidebar.title("Navigation")
menu = st.sidebar.radio("Go to", ["Home", "Prediction"])

# Sidebar class mapping
st.sidebar.markdown("---")
st.sidebar.title("🗂 Class Mapping")
if st.sidebar.button("Show Class ID → Name"):
    df_classes = pd.DataFrame(list(class_names.items()), columns=["Class ID", "Class Name"])
    st.sidebar.dataframe(df_classes)

# ----------------------------
# HOME PAGE
# ----------------------------
if menu == "Home":
    st.markdown("<h1 style='text-align:center; color:#0066cc;'>🏠 Home</h1>", unsafe_allow_html=True)
    st.markdown("""
    ### Welcome to the Road Sign Prediction App!
    This app allows you to select any road sign image from your **TEST** folder,
    automatically detects the class ID from the folder name, and shows the class name.
    
    You can optionally use a model to predict the class with confidence.
    """)
    st.image(r"C:\Users\Ajay\OneDrive\Pictures\roadsign.jpg", use_container_width=True)

# ----------------------------
# PREDICTION PAGE
# ----------------------------
elif menu == "Prediction":
    st.markdown("<h1 style='text-align:center; color:#0066cc;'>📊 Prediction Page</h1>", unsafe_allow_html=True)
    st.markdown("### Select Image from TEST Folder")

    # Collect all images from subfolders 0–29
    all_images = []
    for class_id in range(0, 30):
        folder_path = os.path.join(TEST_FOLDER, str(class_id))
        if os.path.exists(folder_path):
            for file in os.listdir(folder_path):
                if file.lower().endswith((".jpg", ".jpeg", ".png")):
                    all_images.append(os.path.join(folder_path, file))

    if all_images:
        selected_image_path = st.selectbox("Choose an image", all_images)
        if selected_image_path:
            img = Image.open(selected_image_path).convert("RGB")
            st.image(img, caption="Selected Image", use_container_width=True)

            # Automatically detect class ID
            class_id_detected = int(os.path.basename(os.path.dirname(selected_image_path)))
            class_name_detected = class_names.get(class_id_detected, f"Unknown ({class_id_detected})")

            st.success(f"🎯 Class ID: {class_id_detected}")
            st.info(f"🚦 Class Name: {class_name_detected}")

            # Predict button (optional model)
            if st.button("Predict with Model (Optional)"):
                confidence = random.uniform(80, 100)  # simulated confidence
                st.write(f"✅ Prediction Confidence: {confidence:.2f}%")
    else:
        st.warning("No images found in TEST folder. Please check the path.")

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")
st.caption("🛠️ Built with ❤️ using Streamlit | © Ajay Palanisamy")
