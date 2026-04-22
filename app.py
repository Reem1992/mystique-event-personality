import os
from collections import Counter

import streamlit as st

st.set_page_config(page_title="Mystique | Event Personality", page_icon="✨", layout="wide")

# =============================
# BRAND
# =============================
COLORS = {
    "charcoal": "#231F20",
    "taupe": "#BB9980",
    "white": "#FFFFFF",
    "sage": "#989F9F",
    "soft": "#E5E2DC",
    "page": "#D9D5CF",
    "line": "rgba(35,31,32,0.10)",
    "muted": "rgba(35,31,32,0.72)",
}

PERSONALITIES = {
    "Elegant Curator": {
        "description": "You are drawn to beauty, structure, and refined details. Your ideal event feels polished, intentional, and gracefully memorable.",
        "concept_name": "Refined Celebration",
        "concept_description": "A thoughtfully layered event experience that prioritizes elegance, visual harmony, and quiet sophistication. Every element is designed to feel elevated without feeling excessive.",
        "journey": [
            "Elegant welcome and seamless arrival",
            "Visual first impression through curated styling",
            "Structured social flow with subtle hosting cues",
            "Signature main moment centered on beauty and atmosphere",
            "Thoughtful closing detail that feels personal and polished",
        ],
        "look_feel": [
            "Neutral palette with rich accents",
            "Refined florals and soft textures",
            "Elegant tablescape details",
            "Warm, flattering lighting",
        ],
    },
    "Social Connector": {
        "description": "You care most about how people feel together. Your ideal event is warm, welcoming, and designed to spark interaction and genuine connection.",
        "concept_name": "Connected Celebration",
        "concept_description": "An experience-led gathering designed to bring people closer through thoughtful flow, social energy, and a relaxed but elevated atmosphere.",
        "journey": [
            "Warm welcome that sets the tone immediately",
            "Small interaction points that encourage conversation",
            "Flexible seating or movement designed for connection",
            "Shared central moment that brings everyone together",
            "Closing gesture that leaves guests feeling included and remembered",
        ],
        "look_feel": [
            "Warm tones and ambient lighting",
            "Inviting layout and conversational seating",
            "Layered decor with approachable elegance",
            "Soft florals and human-centered details",
        ],
    },
    "Creative Explorer": {
        "description": "You want your event to feel original, expressive, and memorable. You are drawn to ideas that surprise guests and create a strong point of view.",
        "concept_name": "Bold Storytelling",
        "concept_description": "A concept-driven experience designed around surprise, creativity, and visual identity. The event becomes a story guests move through, not just a setting they enter.",
        "journey": [
            "Unexpected welcome detail or immersive first impression",
            "Visually distinctive moments layered throughout the event",
            "Interactive or expressive guest touchpoints",
            "Signature creative centerpiece or themed experience",
            "Memorable closing moment that feels fresh and intentional",
        ],
        "look_feel": [
            "Artistic styling with strong visual contrast",
            "Statement details and unique compositions",
            "Concept-led palette or expressive color",
            "Playful elegance with a creative edge",
        ],
    },
    "Luxury Minimalist": {
        "description": "You appreciate calm elegance and intentional simplicity. Your ideal event feels effortless, clean, and deeply considered.",
        "concept_name": "Quiet Luxury Gathering",
        "concept_description": "A minimal yet elevated event concept where every detail serves a purpose. The atmosphere feels serene, sophisticated, and beautifully restrained.",
        "journey": [
            "Smooth, uncluttered arrival experience",
            "Calm and spacious visual flow",
            "Elegant but understated guest touchpoints",
            "Main experience centered on quality over excess",
            "Clean closing moment with a refined personal detail",
        ],
        "look_feel": [
            "Soft monochrome or muted palette",
            "Clean lines and minimal styling",
            "Premium materials with subtle texture",
            "Warm, low-intensity lighting",
        ],
    },
}

ANSWER_MAP = {
    "A": "Elegant Curator",
    "B": "Social Connector",
    "C": "Creative Explorer",
    "D": "Luxury Minimalist",
}

HYBRID_NAMES = {
    frozenset(["Elegant Curator", "Social Connector"]): "Elegant Connector",
    frozenset(["Elegant Curator", "Creative Explorer"]): "Creative Curator",
    frozenset(["Elegant Curator", "Luxury Minimalist"]): "Refined Minimalist",
    frozenset(["Social Connector", "Creative Explorer"]): "Expressive Connector",
    frozenset(["Social Connector", "Luxury Minimalist"]): "Minimal Socialite",
    frozenset(["Creative Explorer", "Luxury Minimalist"]): "Creative Minimalist",
}

QUESTIONS = [
    {
        "label": "What is the main goal of your event?",
        "options": {
            "A": "Create a refined and memorable experience",
            "B": "Bring people together and encourage connection",
            "C": "Deliver something unique and unexpected",
            "D": "Keep it simple, elegant, and effortless",
        },
    },
    {
        "label": "Which atmosphere best represents your ideal event?",
        "options": {
            "A": "Polished, elegant, and visually cohesive",
            "B": "Warm, energetic, and socially engaging",
            "C": "Creative, bold, and expressive",
            "D": "Calm, minimal, and sophisticated",
        },
    },
    {
        "label": "What kind of experience do you want your guests to have?",
        "options": {
            "A": "Feel impressed by the details and design",
            "B": "Feel connected and engaged with others",
            "C": "Feel inspired and surprised",
            "D": "Feel comfortable and relaxed",
        },
    },
    {
        "label": "Which style do you naturally gravitate toward?",
        "options": {
            "A": "Timeless and refined",
            "B": "Vibrant and welcoming",
            "C": "Artistic and unconventional",
            "D": "Clean and understated",
        },
    },
    {
        "label": "How do you approach planning your event?",
        "options": {
            "A": "I focus on details and structure",
            "B": "I focus on people and interaction",
            "C": "I focus on ideas and creativity",
            "D": "I prefer it to be simple and well-managed",
        },
    },
]

st.markdown(
    f"""
    <style>
        .stApp {{
            background: {COLORS['page']};
            color: {COLORS['charcoal']};
        }}

        .block-container {{
            max-width: 1220px;
            padding-top: 2rem;
            padding-bottom: 3rem;
        }}

        h1, h2, h3, h4, p, label, div {{
            color: {COLORS['charcoal']};
        }}

        [data-testid="stForm"] {{
            border: none !important;
            background: transparent !important;
            padding: 0 !important;
        }}

        [data-testid="stTextInputRootElement"] input,
        [data-testid="stSelectbox"] div[data-baseweb="select"],
        [data-testid="stTextArea"] textarea {{
            background: {COLORS['white']} !important;
            border: 1px solid rgba(35,31,32,0.12) !important;
            border-radius: 14px !important;
        }}

        div[role="radiogroup"] > label {{
            background: rgba(255,255,255,0.72);
            border: 1px solid rgba(35,31,32,0.10);
            padding: 0.85rem 1rem;
            border-radius: 14px;
            margin-bottom: 0.65rem;
        }}

        .stButton > button, .stFormSubmitButton > button, .stDownloadButton > button {{
            width: 100%;
            background: {COLORS['taupe']};
            color: white;
            border: none;
            border-radius: 14px;
            min-height: 3rem;
            font-weight: 600;
        }}

        .stButton > button:hover, .stFormSubmitButton > button:hover, .stDownloadButton > button:hover {{
            background: {COLORS['charcoal']};
            color: white;
        }}

        .m-hero {{
            background: rgba(255,255,255,0.64);
            border: 1px solid rgba(35,31,32,0.10);
            border-radius: 30px;
            padding: 2rem 2.25rem;
            margin-bottom: 1.25rem;
        }}

        .m-card {{
            background: rgba(255,255,255,0.58);
            border: 1px solid rgba(35,31,32,0.10);
            border-radius: 26px;
            padding: 1.5rem;
        }}

        .m-kicker {{
            color: {COLORS['taupe']};
            font-size: 0.95rem;
            letter-spacing: 0.10em;
            text-transform: uppercase;
            font-weight: 700;
            margin-bottom: 0.8rem;
        }}

        .m-title {{
            font-size: 4rem;
            line-height: 1.02;
            font-weight: 800;
            margin-bottom: 0.9rem;
        }}

        .m-sub {{
            font-size: 1.15rem;
            line-height: 1.7;
            color: {COLORS['muted']};
            max-width: 820px;
        }}

        .m-section {{
            color: {COLORS['taupe']};
            font-size: 0.9rem;
            letter-spacing: 0.11em;
            text-transform: uppercase;
            font-weight: 700;
            margin-bottom: 0.9rem;
        }}

        .m-logo-wrap {{
            background: rgba(255,255,255,0.70);
            border: 1px solid rgba(35,31,32,0.10);
            border-radius: 26px;
            padding: 1.35rem;
            text-align: center;
        }}

        .m-step-wrap {{
            display: flex;
            align-items: center;
            gap: 0.7rem;
            flex-wrap: wrap;
        }}

        .m-step {{
            width: 40px;
            height: 40px;
            border-radius: 999px;
            border: 1px solid rgba(35,31,32,0.12);
            display: flex;
            align-items: center;
            justify-content: center;
            background: rgba(255,255,255,0.55);
            font-weight: 600;
        }}

        .m-step.active {{
            background: {COLORS['taupe']};
            color: white;
            border-color: {COLORS['taupe']};
        }}

        .m-divider {{
            height: 1px;
            background: rgba(35,31,32,0.10);
            margin: 1.25rem 0;
        }}

        .m-result-title {{
            font-size: 2.5rem;
            font-weight: 800;
            margin-bottom: 0.35rem;
        }}

        .m-pill {{
            display: inline-block;
            padding: 0.48rem 0.75rem;
            border: 1px solid rgba(35,31,32,0.10);
            border-radius: 999px;
            background: rgba(255,255,255,0.72);
            margin: 0.2rem 0.35rem 0.2rem 0;
        }}

        .m-small {{
            font-size: 0.92rem;
            color: {COLORS['muted']};
        }}

        .m-footer {{
            text-align: center;
            color: {COLORS['muted']};
            text-transform: uppercase;
            letter-spacing: 0.12em;
            font-size: 0.82rem;
            margin-top: 1rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)


def render_logo() -> None:
    for path in ["logo.png", "./logo.png", "assets/logo.png", "./assets/logo.png"]:
        if os.path.exists(path):
            st.image(path, use_container_width=True)
            return
    st.markdown(
        """
        <div style="padding:2rem 0; text-align:center; color:#989F9F; font-size:1.05rem;">
            Add <strong>logo.png</strong> to your app folder
        </div>
        """,
        unsafe_allow_html=True,
    )


def get_result(answers: list[str]) -> dict:
    mapped = [ANSWER_MAP[a] for a in answers]
    counts = Counter(mapped)
    ordered = counts.most_common()

    if len(ordered) == 1 or ordered[0][1] > ordered[1][1]:
        primary = ordered[0][0]
        secondary = None
        final_name = primary
        profile = PERSONALITIES[primary]
    else:
        primary, secondary = ordered[0][0], ordered[1][0]
        final_name = HYBRID_NAMES.get(frozenset([primary, secondary]), f"{primary} + {secondary}")
        p1 = PERSONALITIES[primary]
        p2 = PERSONALITIES[secondary]
        profile = {
            "description": f"You blend the essence of {primary.lower()} with the energy of {secondary.lower()}. Your ideal event balances character, atmosphere, and a strong sense of guest experience.",
            "concept_name": final_name,
            "concept_description": f"This concept merges the strengths of {primary.lower()} and {secondary.lower()} into one cohesive event direction. The result feels intentional, memorable, and tailored to how you want people to feel.",
            "journey": [
                p1["journey"][0],
                p2["journey"][1],
                p1["journey"][2],
                p2["journey"][3],
                "A thoughtful closing moment that ties the whole experience together",
            ],
            "look_feel": list(dict.fromkeys(p1["look_feel"][:2] + p2["look_feel"][:2]))[:4],
        }

    return {
        "primary": primary,
        "secondary": secondary,
        "final_name": final_name,
        "profile": profile,
        "counts": counts,
    }


def build_summary(name: str, event_type: str, city: str, result_data: dict) -> str:
    profile = result_data["profile"]
    title = result_data["final_name"]
    return f"""Your Event Personality: {title}\n\nHi {name or 'there'},\n\nFor your {event_type.lower()} in {city or 'your city'}, your personality result is {title}.\n\nDescription\n{profile['description']}\n\nConcept: {profile['concept_name']}\n{profile['concept_description']}\n\nGuest Experience Journey\n- {profile['journey'][0]}\n- {profile['journey'][1]}\n- {profile['journey'][2]}\n- {profile['journey'][3]}\n- {profile['journey'][4]}\n\nLook & Feel\n- {profile['look_feel'][0]}\n- {profile['look_feel'][1]}\n- {profile['look_feel'][2]}\n- {profile['look_feel'][3]}\n\nMystique can now turn this into a tailored event concept designed around your audience, atmosphere, and desired guest journey.\n"""


# =============================
# HEADER
# =============================
hero_left, hero_right = st.columns([1.9, 0.8], gap="large")

with hero_left:
    st.markdown(
        """
        <div class="m-hero">
            <div class="m-kicker">Mystique Experience Design</div>
            <div class="m-title">Find Your Event Personality</div>
            <div class="m-sub">
                Answer five quick questions and discover the kind of event experience that fits you best — from mood and atmosphere to guest journey and visual direction.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with hero_right:
    st.markdown('<div class="m-logo-wrap">', unsafe_allow_html=True)
    render_logo()
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="m-card" style="margin-bottom:1rem;">', unsafe_allow_html=True)
st.markdown(
    """
    <div class="m-step-wrap">
        <div class="m-step active">1</div>
        <div class="m-step">2</div>
        <div class="m-step">3</div>
        <div class="m-step">4</div>
        <div class="m-step">5</div>
        <div style="margin-left:1rem; font-size:1.1rem;"><strong style="color:#BB9980;">Step 1 of 5</strong> &nbsp; • &nbsp; <span style="color:rgba(35,31,32,0.72);">Client Details</span></div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="m-card">', unsafe_allow_html=True)
st.markdown('<div class="m-section">Client Details</div>', unsafe_allow_html=True)

with st.form("mystique_form"):
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        name = st.text_input("First Name", placeholder="Enter your first name")
    with c2:
        event_type = st.selectbox(
            "What are you planning?",
            [
                "Wedding",
                "Engagement",
                "Birthday",
                "Baby Shower",
                "Corporate Event",
                "Dinner Gathering",
                "Private Celebration",
                "Other",
            ],
        )

    c3, c4 = st.columns(2, gap="medium")
    with c3:
        city = st.text_input("City", placeholder="Enter your city")
    with c4:
        contact_method = st.selectbox("Preferred contact method", ["WhatsApp", "Email"])

    contact_info = st.text_input("WhatsApp Number or Email", placeholder="Enter your contact information")

    st.markdown('<div class="m-divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="m-section">The Quiz</div>', unsafe_allow_html=True)

    answers = []
    for idx, q in enumerate(QUESTIONS, start=1):
        opts = [f"{key}) {value}" for key, value in q["options"].items()]
        picked = st.radio(f"{idx}. {q['label']}", opts, key=f"q_{idx}")
        answers.append(picked[0])

    submitted = st.form_submit_button("Reveal My Event Personality")

st.markdown('</div>', unsafe_allow_html=True)

if submitted:
    result = get_result(answers)
    profile = result["profile"]

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    st.markdown('<div class="m-card">', unsafe_allow_html=True)
    st.markdown('<div class="m-section">Your Result</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="m-result-title">The {result["final_name"]}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="m-small" style="font-size:1.05rem; line-height:1.8; margin-bottom:1rem;">{profile["description"]}</div>',
        unsafe_allow_html=True,
    )

    r1, r2 = st.columns([1.2, 0.8], gap="large")
    with r1:
        st.markdown(f"### {profile['concept_name']}")
        st.write(profile["concept_description"])
        st.markdown("#### Guest Experience Journey")
        for item in profile["journey"]:
            st.markdown(f"- {item}")

    with r2:
        st.markdown("#### Look & Feel")
        for item in profile["look_feel"]:
            st.markdown(f'<div class="m-pill">{item}</div>', unsafe_allow_html=True)
        st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
        st.markdown("#### Next Step")
        st.write(
            "Want a personalized version of this experience? Mystique can turn this into a tailored event concept based on your audience, goals, and desired atmosphere."
        )

    summary = build_summary(name, event_type, city, result)
    st.download_button(
        "Download My Summary",
        summary,
        file_name="mystique_event_personality_result.txt",
        mime="text/plain",
    )
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('<div class="m-footer">AI-Assisted Concept | Structured Experience Design</div>', unsafe_allow_html=True)
