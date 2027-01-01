import streamlit as st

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
