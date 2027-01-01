import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.header("📌 Project Information")
        st.markdown(
            """
- **Title:** AI WasteValue v2 — Identify the Value Hidden in Waste
- **Powered By:** AI Vision, OCR & Streamlit
- **Market:** Mysuru, Karnataka (₹)
- **Problem:** People discard electronics, plastics, metals, and household items that can still be reused, repaired, or properly recycled.
- **Idea:** Snap or upload a photo of an item so it can be identified, classified by material and condition, read via OCR, valued in **₹**, checked for reusable parts, and matched with local scrap buyers.
            """
        )

        st.markdown("### 🎯 Project Objectives (1–9)")
        st.markdown(
            """
1. **Automated Waste & Material Identification:** Classify household, electronic, plastic, and metal waste via AI vision.
2. **OCR-Assisted Label & Text Scan:** Read serial numbers, brand labels, and recycling codes.
3. **Reusable Component Detection:** Spot recoverable parts before full scrapping.
4. **Multi-Stream INR (₹) Valuation:** Estimate fair value in **₹** across reuse and scrap streams.
5. **Segregation & Recycling Guidance:** Recommend practical sorting, repair, or recycling steps.
6. **Mysuru Scrap & Pickup Matching:** Connect with local scrap buyers in **Mysuru, Karnataka**.
7. **Direct WhatsApp Dispatch:** Send ready-to-share item and valuation details to local buyers.
8. **Modular Architecture:** Keep routing, services, and UI components cleanly separated.
9. **Fault-Tolerant & Low-Latency Reliability:** Downscale images and maintain safe fallback handling during API timeouts.
            """
        )
