import urllib.parse
import streamlit as st
from config import WASTE_COLLECTION_CENTERS


def _detect_waste_bucket(context_text: str) -> str:
    text = (context_text or "").lower()
    if any(k in text for k in ["e-waste", "electronic", "battery", "charger", "circuit", "pcb", "cable"]):
        return "ewaste"
    if any(k in text for k in ["hazardous", "aerosol", "chemical", "paint", "toxic", "medical", "syringe"]):
        return "hazardous"
    if any(k in text for k in ["wet", "organic", "kitchen", "food", "vegetable", "fruit", "compost", "garden"]):
        return "wet_organic"
    return "dry_recyclable"


def render_ewaste_collection_centers(context_text: str, area: str = "Mysuru"):
    bucket_key = _detect_waste_bucket(context_text)
    section = WASTE_COLLECTION_CENTERS[bucket_key]

    st.markdown("---")
    st.subheader(section["title"])

    if section["notice_type"] == "warning":
        st.warning(section["notice"])
    else:
        st.info(section["notice"])

    for center in section["centers"]:
        with st.container(border=True):
            st.markdown(f"**{center['name']}**")
            st.caption(center["type"])
            st.write(f"📍 {center['address']}")
            st.write(f"📞 {center['phone']}")

    query = urllib.parse.quote_plus(section["maps_query"].replace("Mysuru", area))
    st.link_button(
        "🔎 Search Matching Collection Centers on Google Maps",
        f"https://www.google.com/maps/search/{query}",
        use_container_width=True,
    )
