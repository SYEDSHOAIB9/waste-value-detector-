import requests
import streamlit as st
from config import BACKEND_URL
from components.whatsapp_connect import render_whatsapp_section

def render_step3_analysis(img, img_bytes, scan_meta):
    img_hash, item_category_hint, condition, approx_weight, extracted_text = scan_meta
    with st.container(border=True):
        st.markdown('<span class="step-badge">Step 3 • Dual AI Engine</span>', unsafe_allow_html=True)
        st.subheader("🔬 Waste Analysis & 💰 Value Detector")
        if img is not None and img_bytes is not None and img_hash is not None:
            state_signature = f"{img_hash}_{item_category_hint}_{condition}_{approx_weight}"
            run_clicked = st.button("🚀 Run Waste Analysis & Value Detector", type="primary", use_container_width=True)
            if (run_clicked or st.session_state.get("last_step3_sig") != state_signature) and not st.session_state.get("api_error"):
                with st.spinner("🤖 Background engine is calculating material recovery & Karnataka scrap rates (₹)..."):
                    try:
                        res = requests.post(f"{BACKEND_URL}/api/analyze", files={"file": ("item.jpg", img_bytes, "image/jpeg")}, data={"object_name": st.session_state.get("auto_obj_name", "Scanned Item"), "category": item_category_hint, "condition": condition, "weight": approx_weight, "ocr_text": extracted_text or ""}, timeout=300)
                        if res.status_code == 200:
                            st.session_state["step3_result"] = res.json()
                            st.session_state["last_step3_sig"] = state_signature
                        else:
                            st.error(f"⚠️ Step 3 Backend Error: {res.text}")
                    except Exception as e:
                        st.error(f"⚠️ Step 3 Connection Error: {e}")
            result = st.session_state.get("step3_result")
            if result:
                parts_total = sum(p.get("estimated_value_inr", 0) for p in result.get("reusable_components", []))
                spoken_parts = ", ".join(
                    f"{p.get('part_name', 'part')} worth {p.get('estimated_value_inr', 0)} rupees"
                    for p in result.get("reusable_components", [])
                    if p.get("part_name")
                )
                st.session_state["spoken_summary"] = (
                    f"Step 3 report for {result.get('object_name', 'scanned item')}. "
                    f"Waste type: {result.get('waste_type', 'general')}. "
                    f"Recommended action: {result.get('recommended_action', 'recycle')}. "
                    f"Estimated scrap value is {result.get('scrap_value_inr', 0)} rupees and maximum recovery value is {max(result.get('repair_resale_value_inr', 0), parts_total)} rupees. "
                    f"Recyclability is {result.get('recyclability_percentage', 0)} percent. "
                    + (f"Reusable components: {spoken_parts}. " if spoken_parts else "")
                    + f"{result.get('why_this_action', '')}"
                )
                max_val = max(result["repair_resale_value_inr"], parts_total)
                st.markdown(f"""
                <div class="dual-banner">
                    <div class="waste-card">
                        <div class="card-tag">🔬 WASTE ANALYSIS</div>
                        <div class="card-main">{result['object_name']}</div>
                        <div class="card-sub">Action: <b>{result['recommended_action']}</b> | {result['recyclability_percentage']}% Recoverable</div>
                    </div>
                    <div class="value-card">
                        <div class="card-tag">💰 VALUE DETECTOR</div>
                        <div class="card-main">₹{result['scrap_value_inr']} – ₹{max_val}</div>
                        <div class="card-sub">Parts Sum: <b>₹{parts_total}</b> | Score: <b>{result['value_score_out_of_100']}/100</b></div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                if result.get("item_description"):
                    st.info(f"📋 **Item Description:** {result['item_description']}")
                tab_both, tab_waste, tab_value = st.tabs(["📊 Combined Overview", "♻️ Detailed Waste Analysis", "💰 Detailed Value Detector"])
                with tab_both:
                    c1, c2 = st.columns(2)
                    with c1:
                        st.markdown("#### ♻️ Waste Classification")
                        st.write(f"**Waste Type:** {result['waste_type']}")
                        st.write(f"**Disposal Bin:** `{result['disposal_category']}`")
                        st.write(f"**Hazard Level:** {result['environmental_hazard_level']}")
                        st.progress(min(max(int(result["recyclability_percentage"]), 5), 100), text=f"Recyclability: {result['recyclability_percentage']}%")
                    with c2:
                        st.markdown("#### 💰 Valuation Breakdown")
                        st.write(f"**Direct Scrap Value:** ₹{result['scrap_value_inr']}")
                        st.write(f"**Max Recovery Value:** ₹{max_val}")
                        st.write(f"**Recoverable Streams:** {len(result['reusable_components'])} detected")
                        st.progress(min(max(int(result["value_score_out_of_100"]), 5), 100), text=f"Value Recovery Score: {result['value_score_out_of_100']}/100")
                with tab_waste:
                    st.info(f"**💡 AI Recommendation ({result['recommended_action']}):** {result['why_this_action']}")
                    st.markdown("**🧱 Material Composition:**")
                    for mat in result["primary_materials"]:
                        st.markdown(f"- {mat}")
                    st.markdown("**📋 Responsible Recovery & Segregation Steps:**")
                    for i, step in enumerate(result["recovery_steps"], 1):
                        st.markdown(f"**{i}.** {step}")
                with tab_value:
                    v1, v2, v3 = st.columns(3)
                    v1.metric("🔩 Unsorted Scrap Value", f"₹{result['scrap_value_inr']}")
                    v2.metric("🧩 Sorted Streams Sum", f"₹{parts_total}")
                    v3.metric("🌟 Max Recovery Value", f"₹{max_val}")
                    st.markdown("#### 🔩 Component / Material Value Detector")
                    for part in result["reusable_components"]:
                        st.markdown(f"- **{part['part_name']}** ({part['material']}) — **₹{part['estimated_value_inr']}**\n  *Note: {part['condition_note']}*")
                render_whatsapp_section(result, approx_weight, item_category_hint)
        else:
            st.info("👈 Upload a photo in Step 1 to run live AI detection!")
