import os
import streamlit as st
from PIL import Image
from components.bluetooth_helper import find_latest_bluetooth_image

def render_step1_input():
    img, img_bytes = None, None
    with st.container(border=True):
        st.markdown('<span class="step-badge">Step 1 • Input</span>', unsafe_allow_html=True)
        st.subheader("📸 Scan Unwanted Item")
        source = st.radio("Input Method:", ["Upload Photo", "📱 Bluetooth Phone", "Laptop Camera"], horizontal=True)
        if source == "📱 Bluetooth Phone":
            if st.button("🔄 Auto-Fetch Latest Bluetooth Photo", use_container_width=True):
                latest = find_latest_bluetooth_image()
                if latest:
                    st.session_state["bt_img_path"] = latest
                else:
                    st.warning("No recent image found in Windows folders.")
            if "bt_img_path" in st.session_state and os.path.exists(st.session_state["bt_img_path"]):
                with open(st.session_state["bt_img_path"], "rb") as f:
                    img_bytes = f.read()
                img = Image.open(st.session_state["bt_img_path"])
                st.image(img, caption="Received via Bluetooth", use_container_width=True)
            bt_up = st.file_uploader("Or browse image:", type=["jpg", "jpeg", "png", "webp"])
            if bt_up:
                img_bytes = bt_up.getvalue()
                img = Image.open(bt_up)
                st.image(img, caption="Bluetooth Item", use_container_width=True)
        elif source == "Upload Photo":
            up = st.file_uploader("Upload unwanted item photo", type=["jpg", "jpeg", "png", "webp"])
            if up:
                img_bytes = up.getvalue()
                img = Image.open(up)
                st.image(img, caption="Scanned Item", use_container_width=True)
        else:
            cam = st.camera_input("Capture item")
            if cam:
                img_bytes = cam.getvalue()
                img = Image.open(cam)
                st.image(img, caption="Captured Item", use_container_width=True)
    return img, img_bytes
