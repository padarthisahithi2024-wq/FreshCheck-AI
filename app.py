import streamlit as st
from PIL import Image, ImageStat, ImageFilter
import numpy as np
from io import BytesIO

st.set_page_config(page_title="FreshCheck Lite", page_icon="🥑", layout="centered")

st.markdown("""
<style>
    .main {max-width: 900px; padding-top: 2rem;}
    .hero {padding: 1.4rem; border-radius: 18px; background: linear-gradient(120deg,#e7f8ed,#f3fff7); margin-bottom: 1rem;}
    .hero h1 {color:#176b3a; margin-bottom:.25rem;}
    .muted {color:#52665a;}
    .result {padding:1rem 1.2rem; border-radius:14px; background:#f5faf6; border:1px solid #d9eadf;}
    div[data-testid="stMetric"] {background:#f7fbf8; padding:12px; border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
<h1>🥑 FreshCheck Lite</h1>
<p class="muted">A simple image-based freshness learning demo for fruits and vegetables.</p>
</div>
""", unsafe_allow_html=True)

st.info(
    "This is a lightweight visual demo, not a validated food-safety detector. "
    "It uses basic image colour and texture signals; it cannot detect internal spoilage, "
    "bacteria, toxins, or guarantee that food is safe to eat."
)

st.subheader("1. Upload a food image")
uploaded = st.file_uploader("Choose a JPG, JPEG or PNG image", type=["jpg", "jpeg", "png"])

def visual_demo_score(img):
    """Return an illustrative visual-condition score, not a food-safety prediction."""
    rgb = img.convert("RGB").resize((256, 256))
    arr = np.asarray(rgb).astype(np.float32) / 255.0

    # Basic visual signals only; these are intentionally presented as a demo score.
    brightness = float(arr.mean())
    saturation = float((arr.max(axis=2) - arr.min(axis=2)).mean())
    gray = np.asarray(rgb.convert("L"), dtype=np.uint8)
    edges = np.asarray(rgb.convert("L").filter(ImageFilter.FIND_EDGES), dtype=np.float32)
    texture = float(edges.mean() / 255.0)

    # A neutral score centered around 70; visual signals shift it modestly.
    score = 70.0
    score += (brightness - 0.5) * 22
    score += (saturation - 0.25) * 18
    score -= max(0.0, texture - 0.12) * 35
    score = int(np.clip(score, 35, 95))
    return score, brightness, saturation, texture

if uploaded:
    try:
        image = Image.open(uploaded).convert("RGB")
        st.subheader("2. Image preview")
        st.image(image, caption="Uploaded food image", use_container_width=True)

        if st.button("✨ Analyse image", type="primary", use_container_width=True):
            with st.spinner("Analysing basic visual features..."):
                score, brightness, saturation, texture = visual_demo_score(image)

            st.subheader("3. Visual demo result")
            st.metric("Illustrative visual score", f"{score}/100")
            if score >= 70:
                label = "Looks visually brighter / more colourful"
                advice = "The image has visual characteristics that score higher in this simple demo."
            elif score >= 55:
                label = "Mixed visual characteristics"
                advice = "The image has a mixture of visual characteristics. Inspect the food directly."
            else:
                label = "Less favourable visual characteristics"
                advice = "The image has visual characteristics that score lower in this simple demo."

            st.markdown(f'<div class="result"><h3>{label}</h3><p>{advice}</p></div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns(3)
            c1.metric("Brightness", f"{brightness:.2f}")
            c2.metric("Colour variation", f"{saturation:.2f}")
            c3.metric("Edge / texture", f"{texture:.2f}")
            st.caption(
                "These numbers describe pixels in the uploaded photo only. "
                "They are not a trained model's confidence and must not be used to decide whether food is safe."
            )
    except Exception as exc:
        st.error(f"Could not read this image: {exc}")

st.divider()
st.subheader("How to use this demo")
st.markdown("""
1. Upload a clear photo of one fruit or vegetable.
2. Click **Analyse image**.
3. Review the visual score and image features.
4. Check the actual food for mould, unusual smell, sliminess, damage, or other spoilage signs. When in doubt, discard it.
""")

with st.expander("About this project"):
    st.write(
        "FreshCheck Lite is a beginner-friendly Streamlit project. It avoids TensorFlow and large model files, "
        "so it is easier to install and run on a typical Windows laptop. The image analysis is a transparent "
        "heuristic demonstration, not a scientifically validated freshness classifier."
    )
