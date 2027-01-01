import streamlit as st

GUIDES = {
    "paper": {
        "icon": "📦",
        "label": "Paper",
        "title": "📦 Paper, Cardboard & Books — Reuse, Recycling & Compost Guide",
        "how": "Keep clean newspapers, textbooks, and corrugated cardboard completely dry and free of food oil or plastic tape. Only plain, unbleached, non-glossy shredded paper or cardboard can be used as a carbon 'brown' layer in a compost pit; glossy or laminated paper should go to recycling rather than soil.",
        "where": "Donate usable textbooks and notebooks to local students or libraries in Mysuru, or hand over clean dry paper/cardboard to local scrap/Raddi buyers (₹10–₹16/kg) or Mysuru City Corporation (MCC) Dry Waste Collection Centers (DWCC).",
        "steps": "1) Separate clean, reusable books from damaged or torn sheets. 2) Flatten cardboard boxes and remove heavy plastic tape/staples. 3) Keep dry in a ventilated bundle or dry-waste bag. 4) Use Step 3 WhatsApp dispatch to contact a Mysuru buyer or donate usable books.",
    },
    "plastic": {
        "icon": "🧴",
        "label": "Plastics",
        "title": "🧴 Plastics & Polymer Bottles — Proper Recycling & Disposal Guide",
        "how": "Never dig a pit or bury plastic in soil—plastics take hundreds of years to break down, block soil drainage and root growth, and release microplastics. Rinse out food or liquid residue, let dry completely, and separate rigid containers from thin film wrappers.",
        "where": "Take clean dry plastics to Mysuru City Corporation (MCC) Dry Waste Collection Centers (DWCC), verified local Kabadiwalas (₹12–₹22/kg), or authorized plastic recyclers.",
        "steps": "1) Empty and rinse bottles, jars, and containers. 2) Air-dry them so they don't attract pests or mold. 3) Crush bottles to save space and group by type if possible. 4) Send item details via Step 3 for pickup or drop at a dry-waste center.",
    },
    "ewaste": {
        "icon": "🔌",
        "label": "E-Waste",
        "title": "🔌 Electronic & E-Waste — Safe Recovery & Authorized Disposal",
        "how": "Never bury electronics, circuit boards, or batteries in the ground—heavy metals and lithium compounds can contaminate soil and groundwater and create fire hazards. Keep items dry, intact, and away from heat or moisture.",
        "where": "Hand over to KSPCB-authorized e-waste collection centers or certified electronics recyclers in Mysuru (such as industrial area drop-off points or registered e-waste drives), or recover reusable parts safely.",
        "steps": "1) Back up and erase personal data from phones, drives, or devices. 2) Remove loose batteries carefully and tape exposed terminals. 3) Pack components dry in a sturdy box without crushing casings. 4) Route reusable parts or e-waste to an authorized recycler.",
    },
    "metals": {
        "icon": "🥫",
        "label": "Metals",
        "title": "🥫 Aluminum, Copper & Steel Metals — High-Value Scrap Recovery",
        "how": "Do not bury metals in the ground—metals are valuable recyclable resources and burying them wastes material recovery potential. Keep metal items clean and dry so rust or grime doesn't lower their scrap value.",
        "where": "Sell directly to local scrap buyers and dealers in Mysuru (such as Ashoka Road, Convent Road, Lashkar Mohalla, or doorstep Kabadiwalas, depending on metal grade and weight).",
        "steps": "1) Rinse food cans/tins and peel off paper labels where practical. 2) Separate non-magnetic metals (aluminum, copper, brass) from iron/steel using a magnet. 3) Store dry in a bin or sack. 4) Check Step 3 valuation and message a Mysuru buyer via WhatsApp.",
    },
    "organic": {
        "icon": "🌱",
        "label": "Organic Pit",
        "title": "🌱 Wet Organic & Garden Waste — How to Dig & Manage a Ground Compost Pit",
        "how": "Biodegradable kitchen scraps (vegetable/fruit peels, tea leaves, coffee grounds) and garden trimmings are suitable for ground pit composting. Avoid meat, dairy, oily foods, diseased plants, or pet waste in an open backyard pit if you want odor-free composting.",
        "where": "Use an outdoor backyard garden spot or kitchen garden away from drinking-water wells and standing water, or use Mysuru City Corporation (MCC) wet-waste collection.",
        "steps": "1) Dig a pit about 2–3 ft deep and 2 ft wide in a well-drained spot. 2) Place a 3–4 inch base of dry twigs, coconut coir, or dry leaves at the bottom for drainage and airflow. 3) Add a layer of wet kitchen waste, then cover with dry leaves/garden browns and a thin layer of soil. 4) Keep moist like a wrung-out sponge (not waterlogged), turn every 7–10 days for oxygen, and harvest dark crumbly compost in ~6–8 weeks.",
    },
}

def apply_custom_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600&display=swap');

        html, body, [class*="css"] {
            font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Plus Jakarta Sans', sans-serif;
        }

        @keyframes ambientShift {
            0%   { background-position: 0% 50%; }
            50%  { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        @keyframes liquidFloat {
            from { opacity: 0; transform: translateY(10px) scale(0.99); }
            to   { opacity: 1; transform: translateY(0) scale(1); }
        }

        @keyframes iconBob {
            0%, 100% { transform: translateY(0px); }
            50%      { transform: translateY(-2px); }
        }

        .stApp {
            background:
                radial-gradient(circle at 15% 12%, rgba(52, 211, 153, 0.24), transparent 38%),
                radial-gradient(circle at 85% 18%, rgba(56, 189, 248, 0.24), transparent 40%),
                radial-gradient(circle at 50% 90%, rgba(167, 243, 208, 0.28), transparent 45%),
                linear-gradient(135deg, #eefaf5 0%, #f5f9ff 50%, #e7f5ff 100%);
            background-size: 160% 160%;
            animation: ambientShift 18s ease-in-out infinite;
            color: #0f172a !important;
        }

        section[data-testid="stSidebar"] {
            background: rgba(255, 255, 255, 0.65) !important;
            backdrop-filter: blur(24px) saturate(180%) !important;
            -webkit-backdrop-filter: blur(24px) saturate(180%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.78) !important;
            box-shadow: 4px 0 24px rgba(15, 23, 42, 0.05) !important;
        }

        div[data-testid="stVerticalBlockBorderWrapper"] {
            background: linear-gradient(
                145deg,
                rgba(255, 255, 255, 0.78) 0%,
                rgba(255, 255, 255, 0.58) 100%
            ) !important;
            backdrop-filter: blur(22px) saturate(180%) !important;
            -webkit-backdrop-filter: blur(22px) saturate(180%) !important;
            border: 1px solid rgba(255, 255, 255, 0.88) !important;
            box-shadow:
                inset 0 1px 1px rgba(255, 255, 255, 0.92),
                0 14px 30px -10px rgba(6, 78, 59, 0.11),
                0 4px 12px -2px rgba(15, 23, 42, 0.05) !important;
            border-radius: 24px !important;
            padding: 20px !important;
            animation: liquidFloat 0.42s cubic-bezier(0.22, 1, 0.36, 1) both;
            transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
        }
        div[data-testid="stVerticalBlockBorderWrapper"]:hover {
            transform: translateY(-3px);
            border-color: rgba(16, 185, 129, 0.65) !important;
        }

        .hero-box {
            background:
                radial-gradient(circle at 20% 15%, rgba(255, 255, 255, 0.28), transparent 45%),
                linear-gradient(125deg, rgba(6, 78, 59, 0.88) 0%, rgba(4, 120, 87, 0.84) 52%, rgba(2, 132, 199, 0.86) 100%);
            backdrop-filter: blur(24px) saturate(180%);
            -webkit-backdrop-filter: blur(24px) saturate(180%);
            border: 1px solid rgba(255, 255, 255, 0.42);
            box-shadow:
                inset 0 1px 1px rgba(255, 255, 255, 0.55),
                0 16px 34px -10px rgba(6, 78, 59, 0.26);
            padding: 20px 26px;
            border-radius: 26px;
            margin-bottom: 10px;
            animation: liquidFloat 0.35s cubic-bezier(0.22, 1, 0.36, 1) both;
        }
        .hero-pill {
            display: inline-block;
            background: rgba(255, 255, 255, 0.22);
            backdrop-filter: blur(12px);
            color: #ffffff !important;
            border: 1px solid rgba(255, 255, 255, 0.42);
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            text-transform: uppercase;
            margin-bottom: 6px;
        }
        .hero-title {
            font-size: 1.9rem;
            font-weight: 800;
            color: #ffffff !important;
            margin: 0;
            letter-spacing: -0.025em;
            line-height: 1.2;
        }
        .hero-sub {
            color: rgba(236, 253, 245, 0.95) !important;
            font-size: 0.94rem;
            font-weight: 500;
            margin-top: 5px;
        }

        /* Compact Liquid Glass Stream Bar */
        .stream-strip {
            background: linear-gradient(120deg, rgba(255,255,255,0.82), rgba(209,250,229,0.66), rgba(224,242,254,0.82));
            backdrop-filter: blur(20px) saturate(180%);
            -webkit-backdrop-filter: blur(20px) saturate(180%);
            border: 1px solid rgba(255,255,255,0.92);
            box-shadow: inset 0 1px 1px rgba(255,255,255,0.95), 0 8px 20px rgba(15,23,42,0.06);
            border-radius: 20px;
            padding: 8px 16px;
            margin-bottom: 8px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 10px;
        }

        /* Scrollable Expanded Guide Drawer */
        .glass-guide-box {
            background: rgba(255, 255, 255, 0.88);
            backdrop-filter: blur(22px) saturate(180%);
            -webkit-backdrop-filter: blur(22px) saturate(180%);
            border: 1px solid rgba(255, 255, 255, 0.95);
            box-shadow: 0 12px 26px rgba(6, 78, 59, 0.11);
            border-radius: 20px;
            padding: 12px 16px;
            margin-bottom: 10px;
            animation: liquidFloat 0.25s ease-out both;
        }
        .glass-guide-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 10px;
            margin-top: 8px;
        }
        .glass-guide-col {
            border-radius: 14px;
            padding: 10px 12px;
            max-height: 125px;
            overflow-y: auto;
            font-size: 0.82rem;
            line-height: 1.48;
            color: #0f172a;
        }
        .col-blue  { background: rgba(240, 249, 255, 0.92); border: 1px solid #bae6fd; }
        .col-green { background: rgba(236, 253, 245, 0.92); border: 1px solid #a7f3d0; }
        .col-slate { background: rgba(248, 250, 252, 0.95); border: 1px solid #cbd5e1; }

        .step-badge {
            background: linear-gradient(90deg, rgba(5, 150, 105, 0.92) 0%, rgba(13, 148, 136, 0.92) 100%);
            color: #ffffff !important;
            border: 1px solid rgba(255, 255, 255, 0.45);
            padding: 5px 14px;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            display: inline-block;
            margin-bottom: 10px;
            box-shadow: 0 6px 14px rgba(5, 150, 105, 0.22);
        }

        .dual-banner {
            display: flex;
            gap: 14px;
            margin: 12px 0 18px 0;
            animation: liquidFloat 0.35s ease-out both;
        }
        .waste-card {
            flex: 1;
            background: linear-gradient(145deg, rgba(240, 249, 255, 0.82) 0%, rgba(224, 242, 254, 0.68) 100%);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.85);
            box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.9), 0 10px 22px rgba(2, 132, 199, 0.10);
            border-radius: 20px;
            padding: 16px;
            text-align: center;
        }
        .value-card {
            flex: 1;
            background: linear-gradient(145deg, rgba(236, 253, 245, 0.84) 0%, rgba(209, 250, 229, 0.70) 100%);
            backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.85);
            box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.9), 0 10px 22px rgba(5, 150, 105, 0.12);
            border-radius: 20px;
            padding: 16px;
            text-align: center;
        }
        .card-tag {
            font-size: 0.74rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            color: #0369a1 !important;
        }
        .value-card .card-tag { color: #047857 !important; }
        .card-main {
            font-size: 1.32rem;
            font-weight: 800;
            color: #0f172a !important;
            margin: 6px 0;
        }
        .card-sub {
            font-size: 0.84rem;
            color: #334155 !important;
            font-weight: 600;
        }

        div.stButton > button[kind="primary"],
        div[data-testid="stLinkButton"] > a[kind="primary"] {
            background: linear-gradient(135deg, #059669 0%, #0d9488 100%) !important;
            color: #ffffff !important;
            border: 1px solid rgba(255, 255, 255, 0.45) !important;
            border-radius: 16px !important;
            font-weight: 700 !important;
            padding: 0.58rem 1.15rem !important;
            box-shadow: inset 0 1px 1px rgba(255, 255, 255, 0.45), 0 8px 20px rgba(5, 150, 105, 0.24) !important;
        }

        code {
            font-family: 'JetBrains Mono', monospace !important;
        }
    </style>
    """, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
    <div class="hero-box">
        <div class="hero-pill">♻️ Smart Circular Economy • Mysuru, Karnataka</div>
        <div class="hero-title">AI WasteValue v2 – Household, E-Waste & Scrap Value Detector</div>
        <div class="hero-sub">AI Vision & OCR • Material Recovery Classification & Live Scrap Valuation (₹)</div>
    </div>
    """, unsafe_allow_html=True)

def render_interactive_waste_motion():
    if "active_waste_guide" not in st.session_state:
        st.session_state["active_waste_guide"] = None

    cols = st.columns([2.2, 1, 1, 1, 1, 1.15], gap="small")
    with cols[0]:
        st.markdown(
            '<div style="padding-top:4px;">'
            '<div style="font-size:10px;font-weight:800;text-transform:uppercase;letter-spacing:0.06em;color:#047857;">♻️ Disposal & Pit Guide</div>'
            '<div style="font-size:13px;font-weight:700;color:#0f172a;">Tap an icon to open • Tap again to close</div>'
            '</div>',
            unsafe_allow_html=True,
        )

    keys = ["paper", "plastic", "ewaste", "metals", "organic"]
    for idx, k in enumerate(keys, start=1):
        item = GUIDES[k]
        is_open = st.session_state["active_waste_guide"] == k
        with cols[idx]:
            if st.button(
                f"{item['icon']} {item['label']}",
                key=f"guide_btn_{k}",
                type="primary" if is_open else "secondary",
                use_container_width=True,
            ):
                st.session_state["active_waste_guide"] = None if is_open else k
                st.rerun()

    selected = st.session_state.get("active_waste_guide")
    if selected and selected in GUIDES:
        info = GUIDES[selected]
        st.markdown(
            f"""
            <div class="glass-guide-box">
                <div style="font-size:14px;font-weight:800;color:#065f46;">{info['title']}</div>
                <div class="glass-guide-grid">
                    <div class="glass-guide-col col-blue">
                        <div style="font-weight:800;color:#0369a1;margin-bottom:4px;">1. How to Dispose & Soil Rule</div>
                        <div>{info['how']}</div>
                    </div>
                    <div class="glass-guide-col col-green">
                        <div style="font-weight:800;color:#047857;margin-bottom:4px;">2. Where to Dispose (Mysuru)</div>
                        <div>{info['where']}</div>
                    </div>
                    <div class="glass-guide-col col-slate">
                        <div style="font-weight:800;color:#334155;margin-bottom:4px;">3. Step-by-Step Procedure</div>
                        <div>{info['steps']}</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
