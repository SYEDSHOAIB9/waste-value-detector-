import json
import streamlit.components.v1 as components


def render_speak_button(
    text: str,
    label: str = "🔊 Speak Summary",
    lang: str = "en-IN",
    key: str = "speak_btn",
):
    clean_text = " ".join((text or "").split())
    if not clean_text:
        return

    payload_text = json.dumps(clean_text)
    payload_lang = json.dumps(lang)

    html = f"""
    <div id="{key}_wrap" style="display:flex; gap:8px; align-items:center; margin:6px 0;">
        <button id="{key}_play" type="button"
            style="padding:8px 16px; border-radius:8px; border:1px solid rgba(255,255,255,0.25);
                   background:#10b981; color:#ffffff; font-weight:600; cursor:pointer; font-size:14px;">
            {label}
        </button>
        <button id="{key}_stop" type="button"
            style="padding:8px 12px; border-radius:8px; border:1px solid rgba(255,255,255,0.2);
                   background:#1f2937; color:#ffffff; font-weight:500; cursor:pointer; font-size:14px;">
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
    components.html(html, height=52)
