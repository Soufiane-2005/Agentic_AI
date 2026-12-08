import streamlit as st
from agent import run_travel_agent

st.set_page_config(
    page_title="Wanderly",
    page_icon="✈",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #eef6f4 0%, #f9f7f2 100%);
    }
    [data-testid="stSidebar"] {
        background: #173f3a;
    }
    [data-testid="stSidebar"] * {
        color: #ffffff;
    }
    .hero {
        padding: 2.5rem 3rem;
        border-radius: 24px;
        background: linear-gradient(120deg, #173f3a, #2f665c);
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 16px 40px rgba(23, 63, 58, 0.16);
    }
    .hero h1 {
        color: white;
        font-size: 3rem;
        margin: 0;
    }
    .hero p {
        color: #dcebe7;
        font-size: 1.1rem;
        margin-top: 0.5rem;
    }
    [data-testid="stTextArea"] textarea {
        border-radius: 16px;
        border: 1px solid #d4dfdc;
        background: #ffffff;
        min-height: 180px;
    }
    .stButton button {
        width: 100%;
        border: none;
        border-radius: 999px;
        background: #e68a4f;
        color: white;
        font-weight: 700;
        padding: 0.75rem 1.25rem;
    }
    .stButton button:hover {
        background: #ca7040;
        color: white;
        border: none;
    }
    .plan-card {
        background: #ffffff;
        border-radius: 20px;
        padding: 1.5rem;
        border: 1px solid #e5ece9;
        box-shadow: 0 10px 30px rgba(31, 68, 61, 0.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## Wanderly")
    st.caption("AI travel planning")
    st.markdown("---")
    st.markdown("**Planning tools**")
    st.write("Destinations")
    st.write("Weather")
    st.write("Daily budget")
    st.write("Currency")
    st.write("Calculations")

st.markdown(
    """
    <div class="hero">
        <h1>Plan your next escape</h1>
        <p>Tell Wanderly where you want to go, your dates, interests, and budget.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_main, col_info = st.columns([3, 1], gap="large")

with col_main:
    st.markdown("### Trip details")
    query = st.text_area(
        "Describe your trip",
        placeholder="Example: Plan a 7-day cultural trip to Japan for two people in spring, with a mid-range budget.",
        label_visibility="collapsed",
    )

    generate = st.button("Create my travel plan")

with col_info:
    st.markdown("### Tips")
    st.markdown(
        """
        - Add a destination
        - Include your travel dates
        - Set a daily or total budget
        - Mention food and activity interests
        """
    )

if generate:
    if not query.strip():
        st.warning("Describe your trip before creating a plan.")
    else:
        with st.spinner("Building your itinerary..."):
            output = run_travel_agent(query)

        st.markdown('<div class="plan-card">', unsafe_allow_html=True)
        st.markdown("## Your travel plan")
        st.markdown(output)
        st.markdown("</div>", unsafe_allow_html=True)
