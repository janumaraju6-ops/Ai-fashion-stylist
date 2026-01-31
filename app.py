import streamlit as st
from PIL import Image
import random

st.set_page_config(page_title="AI Fashion Stylist", layout="wide")

# ---------------- UI STYLE ---------------- #

st.markdown("""
<style>
.main {background-color:#f8f8f8;}
.card {
    background:white;
    padding:15px;
    border-radius:15px;
    box-shadow:0 8px 20px rgba(0,0,0,0.1);
}
.title {font-size:40px;font-weight:700;color:#c59d5f}
.subtitle {font-size:18px;color:#555}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown("<div class='title'>Your Personal AI Fashion Stylist</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Smart outfit recommendations powered by AI</div>", unsafe_allow_html=True)

st.divider()

# ---------------- USER INPUT ---------------- #

col1,col2,col3 = st.columns(3)

with col1:
    occasion = st.selectbox("Occasion", ["Wedding","Party","Office","Casual","Festival","Date Night"])

with col2:
    gender = st.selectbox("Gender", ["Male","Female"])

with col3:
    style = st.selectbox("Style", ["Casual","Formal","Streetwear","Ethnic","Luxury","Minimal"])

color = st.text_input("Preferred Color")

season = st.selectbox("Season", ["Summer","Winter","Spring","Autumn"])

uploaded = st.file_uploader("Upload your outfit/body image (optional)", type=["jpg","png","jpeg"])

if uploaded:
    img = Image.open(uploaded)
    st.image(img, width=200)

# ---------------- AI ENGINE (DUMMY) ---------------- #

def generate_outfits():
    images = [
        "https://via.placeholder.com/400x550",
        "https://via.placeholder.com/400x550",
        "https://via.placeholder.com/400x550"
    ]

    outfits = [
        ("Luxury Wedding Look","Silk kurta, gold heels, clutch","Add subtle jewelry"),
        ("Modern Party Fit","Black blazer, satin top, boots","Go monochrome"),
        ("Casual Chic","Denim jacket, tee, sneakers","Loose layers")
    ]

    result=[]
    for i in range(3):
        result.append({
            "name":outfits[i][0],
            "items":outfits[i][1],
            "tips":outfits[i][2],
            "image":images[i]
        })
    return result

# ---------------- GENERATE BUTTON ---------------- #

if st.button("Get AI Recommendations"):

    st.subheader("Recommended Outfits")

    cols = st.columns(3)

    for col,outfit in zip(cols,generate_outfits()):
        with col:
            st.image(outfit["image"], use_column_width=True)
            st.markdown(f"### {outfit['name']}")
            st.write("👕 Items:", outfit["items"])
            st.write("✨ Tips:", outfit["tips"])

# ---------------- TRENDING ---------------- #

st.divider()
st.subheader("🔥 Trending Now")

tcols = st.columns(3)
for t in tcols:
    t.image("https://via.placeholder.com/400x550", use_column_width=True)
    t.write("Trending Style")

