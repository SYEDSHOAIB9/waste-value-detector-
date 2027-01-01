import os

BACKGROUND_API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
if not BACKGROUND_API_KEY and os.path.exists("api_key.txt"):
    with open("api_key.txt", "r") as kf:
        BACKGROUND_API_KEY = kf.read().strip()

AI_MODEL = "gemini-3.5-flash"
BACKEND_URL = "http://127.0.0.1:8000"

CAT_OPTIONS = [
    "Hazardous / Aerosol / Chemical / Paint Cans",
    "Household / Mixed Municipal Waste",
    "Household / Wet Organic & Kitchen Waste",
    "Electronic / E-Waste",
    "Plastic / Polymer / Bottles",
    "Metal / Tin / Aluminum Cans & Utensils",
    "Paper / Cardboard / Glass / Other"
]

COND_OPTIONS = [
    "Segregated / Clean / Reusable",
    "Mixed / Needs Sorting or Repair",
    "Empty / Pressurized / Scrap Only"
]

MYSURU_KABADIWALAS = {
    "APT Scrap Buyers (Doorstep Pickup)": {"phone": "+919902250437", "address": "Hebbal Industrial Area, Mysuru"},
    "Mysore Scrap Traders (Convent Road)": {"phone": "+919880444722", "address": "Convent Road, Lashkar Mohalla, Mysuru"},
    "Classic Enterprises (Lashkar Mohalla)": {"phone": "+919845123456", "address": "Lashkar Mohalla, Mysuru"},
    "Old 2 New Shop (Ashoka Road)": {"phone": "+919741234567", "address": "Ashoka Road, Mysuru"},
    "Rammanahalli Local Scrap Buyer": {"phone": "+919876543210", "address": "Main Road, Rammanahalli, Mysuru"},
    "General WhatsApp Broadcast": {"phone": "", "address": "All Mysuru Buyers (Open Broadcast)"}
}

EWASTE_COLLECTION_CENTERS = [
    {
        "name": "Karosambhav Collection Centre Mysore",
        "type": "Authorized EPR E-Waste Collection Centre",
        "phone": "094815 45728",
        "address": "Beside Indian Petrol Pump, Hanchya, Sunpure Garden, Mysuru - 570019",
    },
    {
        "name": "Electronic Waste Management (E-Waste)",
        "type": "Local E-Waste Collection Point",
        "phone": "094815 45728",
        "address": "Sun Pure Garden, Hanchya, Rammanahalli, Mysuru - 570019",
    },
    {
        "name": "Jagruth Tech Private Limited",
        "type": "E-Waste Recycling Facility (Corporation Compost Plant)",
        "phone": "063642 54606",
        "address": "Corporation Compost Plant, Opp. IL&FS, Visveshwara Nagar, Vidyaranyapura, Mysuru - 570008",
    },
    {
        "name": "NPEWASTE Pvt. Ltd.",
        "type": "E-Waste Recycling Facility",
        "phone": "098456 23188",
        "address": "96, Belawadi Industrial Area, Hutagalli, Mysuru - 570018",
    },
]

WASTE_COLLECTION_CENTERS = {
    "ewaste": {
        "title": "🏛️ Authorized E-Waste Collection Centers (Mysuru)",
        "notice_type": "warning",
        "notice": "Do not mix electronics or batteries with household garbage. Drop them at an authorized e-waste collection center.",
        "maps_query": "authorized e-waste collection center near Mysuru",
        "centers": EWASTE_COLLECTION_CENTERS,
    },
    "hazardous": {
        "title": "⚠️ Hazardous & Chemical Waste Disposal (Mysuru)",
        "notice_type": "warning",
        "notice": "Keep aerosols, paints, chemicals, and medical waste sealed and separate from regular bins. Contact municipal/pollution control authorities for safe disposal.",
        "maps_query": "hazardous waste disposal center near Mysuru",
        "centers": [
            {
                "name": "Karnataka State Pollution Control Board (KSPCB) – Mysuru",
                "type": "Hazardous Waste Compliance & Authorized Disposal Guidance",
                "phone": "0821-2519411",
                "address": "Plot No-436, KRS Road, Hebbal Industrial Area, Metagalli, Mysuru - 570016",
            },
            {
                "name": "Mysuru City Corporation (MCC) – Solid Waste Helpline",
                "type": "Municipal Hazardous & Special Waste Guidance",
                "phone": "0821-2418816",
                "address": "Sayyaji Rao Road, Agrahara, Chamrajpura, Mysuru - 570004",
            },
        ],
    },
    "wet_organic": {
        "title": "🌱 Wet & Organic Household Waste Centers (Mysuru)",
        "notice_type": "info",
        "notice": "Place kitchen scraps and biodegradable waste in the Green Bin for daily municipal collection or home composting.",
        "maps_query": "compost plant wet waste collection center near Mysuru",
        "centers": [
            {
                "name": "MCC Zero Waste Management Plant (Hebbal)",
                "type": "Municipal Segregated & Organic Waste Processing",
                "phone": "0821-2418816",
                "address": "Lokanayaka Nagar, Hebbal 1st Stage, Mysuru - 570016",
            },
            {
                "name": "MCC Corporation Compost Plant (Vidyaranyapura)",
                "type": "Municipal Composting Facility",
                "phone": "0821-2418816",
                "address": "Visveshwara Nagar, Vidyaranyapura, Mysuru - 570008",
            },
        ],
    },
    "dry_recyclable": {
        "title": "♻️ Dry, Household & Recyclable Waste Centers (Mysuru)",
        "notice_type": "info",
        "notice": "Keep plastic, paper, metal, glass, and textile waste clean and dry in the Blue Bin, or hand it over to a municipal Zero Waste plant or local scrap buyer.",
        "maps_query": "dry waste collection recycling center near Mysuru",
        "centers": [
            {
                "name": "MCC Zero Waste Management Plant (Hebbal)",
                "type": "Municipal Dry Waste & Segregated Drop-off",
                "phone": "0821-2418816",
                "address": "Lokanayaka Nagar, Hebbal 1st Stage, Mysuru - 570016",
            },
            {
                "name": "APT Scrap Buyers (Doorstep Pickup)",
                "type": "Dry Recyclables (Plastic, Metal, Paper)",
                "phone": "+919902250437",
                "address": "Hebbal Industrial Area, Mysuru",
            },
            {
                "name": "Rammanahalli Local Scrap Buyer",
                "type": "Neighborhood Dry Waste & Scrap Drop-off",
                "phone": "+919876543210",
                "address": "Main Road, Rammanahalli, Mysuru",
            },
        ],
    },
}
