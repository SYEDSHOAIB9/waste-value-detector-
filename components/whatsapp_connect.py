import urllib.parse
import streamlit as st
from config import MYSURU_KABADIWALAS

def render_whatsapp_section(result, approx_weight, item_category_hint):
    st.markdown("---")
    st.markdown("### 📱 Send Details to Verified Kabadiwala (Mysuru)")
    selected_dealer = st.selectbox("Select Buyer / Kabadiwala in Mysuru:", list(MYSURU_KABADIWALAS.keys()))
    dealer_info = MYSURU_KABADIWALAS[selected_dealer]
    dealer_phone = dealer_info["phone"]
    dealer_address = dealer_info["address"]
    st.info(f"📍 **Dealer Location:** {dealer_address}")
    msg_content = (
        f"Hello Kabadiwala! 👋\n"
        f"I want to sell scrap items from Rammanahalli, Mysuru:\n\n"
        f"📦 Item: {result['object_name']}\n"
        f"📝 Description: {result.get('item_description', '')}\n"
        f"⚖️ Estimated Weight: {approx_weight} kg\n"
        f"💰 Expected Value: ₹{result['scrap_value_inr']}\n"
        f"♻️ Category: {item_category_hint}\n\n"
        f"Please let me know when you can arrange a pickup!"
    )
    encoded_msg = urllib.parse.quote(msg_content)
    whatsapp_link = f"https://api.whatsapp.com/send?phone={dealer_phone}&text={encoded_msg}" if dealer_phone else f"https://api.whatsapp.com/send?text={encoded_msg}"
    st.link_button("📤 Open WhatsApp with Selected Kabadiwala", whatsapp_link, type="primary", use_container_width=True)
