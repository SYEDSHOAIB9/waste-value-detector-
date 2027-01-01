import hashlib
import json
import streamlit as st
import streamlit.components.v1 as components
from components.styles import apply_custom_styles, render_hero, render_interactive_waste_motion
from components.sidebar import render_sidebar
from components.step1_input import render_step1_input
from components.step2_scanner import render_step2_scanner
from components.step3_analysis import render_step3_analysis
from components.ewaste_centers import render_ewaste_collection_centers

def render_maps_section():
    st.markdown("---")
    st.subheader("🗺️ Find Nearby Scrap Shops & Kabadiwalas")
    st.write("Connect with local scrap buyers or recycling centers to sell your sorted items for cash.")
    col_loc1, col_loc2 = st.columns([2, 1])
    with col_loc1:
        user_location = st.text_input("Enter your Area / City:", value="Rammanahalli, Mysuru")
    with col_loc2:
        st.write("")
        st.write("")
        search_query = f"scrap shops near {user_location}"
        maps_url = f"https://www.google.com/maps/search/{search_query.replace(' ', '+')}"
        st.link_button("🔍 Search on Google Maps", maps_url, use_container_width=True)

def render_speak_button(text: str, label: str = "🔊 Press to Speak Result", lang: str = "en-IN", key: str = "main_voice_speaker"):
    clean_text = " ".join((text or "").split())
    if not clean_text:
        return
    payload_text = json.dumps(clean_text)
    payload_lang = json.dumps(lang)
    html = f"""
    <div id="{key}_wrap" style="display:flex; gap:8px; align-items:center; margin:6px 0;">
        <button id="{key}_play" type="button"
            style="padding:9px 18px; border-radius:999px; border:1px solid rgba(255,255,255,0.45);
                   background:linear-gradient(135deg, #10b981, #0d9488); color:#ffffff; font-weight:700; cursor:pointer; font-size:14px;
                   box-shadow: 0 6px 16px rgba(16, 185, 129, 0.25);">
            {label}
        </button>
        <button id="{key}_stop" type="button"
            style="padding:9px 14px; border-radius:999px; border:1px solid rgba(255,255,255,0.35);
                   background:rgba(15, 23, 42, 0.85); color:#ffffff; font-weight:600; cursor:pointer; font-size:14px;">
            ⏹ Stop
        </button>
    </div>
    <script>
        (function() {{
            const textToSpeak = {payload_text};
            const voiceLang = {payload_lang};
            const playBtn = document.getElementById("{key}_play");
            const stopBtn = document.getElementById("{key}_stop");
            if (!("speechSynthesis" in window)) {{
                playBtn.disabled = true;
                playBtn.innerText = "🔇 Voice not supported";
                return;
            }}
            playBtn.onclick = function() {{
                window.speechSynthesis.cancel();
                const utter = new SpeechSynthesisUtterance(textToSpeak);
                utter.lang = voiceLang;
                utter.rate = 1.0;
                utter.pitch = 1.0;
                window.speechSynthesis.speak(utter);
            }};
            stopBtn.onclick = function() {{
                window.speechSynthesis.cancel();
            }};
        }})();
    </script>
    """
    components.html(html, height=54)

st.set_page_config(page_title="AI WasteValue v2 - Mysuru", page_icon="♻️", layout="wide")

apply_custom_styles()
render_hero()
render_interactive_waste_motion()
render_sidebar()

# Step 1 Window (always shown first; Step 2 and Step 3 stay hidden until an image is loaded)
img, img_bytes = render_step1_input()

if img is not None and img_bytes is not None:
    img_hash = hashlib.md5(img_bytes).hexdigest()

    # Step 2 Window (shown once Step 1 has an image; Step 3 stays hidden until scan finishes)
    scan_meta = render_step2_scanner(img, img_bytes)

    if (
        scan_meta is not None
        and scan_meta[0] is not None
        and st.session_state.get("last_scanned_hash") == img_hash
    ):
        # Step 3 Window (shown once Step 2 scan completes)
        render_step3_analysis(img, img_bytes, scan_meta)

        # Show Mysuru E-Waste & Municipal Collection Centers automatically for e-waste/hazardous items
        ewaste_context = f"{scan_meta} {st.session_state.get('analysis_summary', '')} {st.session_state.get('spoken_summary', '')}"
        render_ewaste_collection_centers(ewaste_context)

latest_report = (
    st.session_state.get("spoken_summary")
    or st.session_state.get("analysis_summary")
    or "Welcome to AI WasteValue v2 for Mysuru. Upload or capture an item photo in Step 1, scan its label in Step 2, and view its value in rupees in Step 3."
)
render_speak_button(
    text=str(latest_report),
    label="🔊 Press to Speak Result",
    lang="en-IN",
    key="main_voice_speaker",
)

render_maps_section()
