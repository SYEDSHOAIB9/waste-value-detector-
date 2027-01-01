import hashlib
import requests
import streamlit as st
from config import BACKEND_URL, CAT_OPTIONS, COND_OPTIONS

def render_step2_scanner(img, img_bytes):
    with st.container(border=True):
        st.markdown('<span class="step-badge">Step 2 • Auto-Detection</span>', unsafe_allow_html=True)
        st.subheader("🔍 AI & OCR Auto-Scanner")
        if img is not None and img_bytes is not None:
            img_hash = hashlib.md5(img_bytes).hexdigest()
            if st.session_state.get("last_scanned_hash") != img_hash:
                with st.spinner("Scanning image & extracting label text..."):
                    try:
                        res = requests.post(
                            f"{BACKEND_URL}/api/scan",
                            files={"file": ("item.jpg", img_bytes, "image/jpeg")},
                            timeout=150,
                        )
                        if res.status_code == 200:
                            auto_data = res.json()
                            st.session_state["api_error"] = None
                        else:
                            st.session_state["api_error"] = res.text
                            auto_data = {}
                    except Exception as e:
                        st.session_state["api_error"] = str(e)
                        auto_data = {}
                    st.session_state["auto_obj_name"] = auto_data.get("detected_object_name", "Scanned Item")
                    st.session_state["w_cat"] = auto_data.get("detected_category") if auto_data.get("detected_category") in CAT_OPTIONS else CAT_OPTIONS[0]
                    st.session_state["w_cond"] = auto_data.get("detected_condition") if auto_data.get("detected_condition") in COND_OPTIONS else COND_OPTIONS[1]
                    st.session_state["w_wt"] = float(min(max(float(auto_data.get("estimated_weight_kg", 1.0)), 0.1), 50.0))
                    st.session_state["w_ocr"] = auto_data.get("ai_read_labels_or_text", "")
                    st.session_state["last_scanned_hash"] = img_hash
                    st.session_state.pop("step3_result", None)
            if st.session_state.get("api_error"):
                st.error(f"⚠️ Backend Error: {st.session_state['api_error']}")
            else:
                st.success(f"✅ **Detected Item:** {st.session_state.get('auto_obj_name')}")
            cat = st.selectbox("📦 Auto-Detected Category:", CAT_OPTIONS, key="w_cat")
            cond = st.select_slider("🛠️ Item Condition:", options=COND_OPTIONS, key="w_cond")
            wt = st.number_input("⚖️ Estimated Weight (kg):", min_value=0.1, max_value=50.0, step=0.1, key="w_wt")
            ocr = st.session_state.get("w_ocr", "")
            st.markdown("**📄 OCR & AI Vision Label Reader:**")
            st.code(ocr if ocr else "No printed text detected", language="text")
            return img_hash, cat, cond, wt, ocr
        else:
            st.info("Upload any photo in Step 1 to automatically identify items.")
            return None, None, None, None, None
