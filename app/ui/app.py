import streamlit as st
import requests

st.set_page_config(
    page_title="Trip Planner",
    page_icon="✈️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    /* GLOBAL */
    .stApp {
        background: linear-gradient(
            to bottom right,
            #F8FAFC,
            #EEF2FF
        );
    }
    .main {
        padding-top: 1rem;
    }
    /* BUTTON */
    .stButton > button {
        width: 100%;
        height: 3.2rem;
        border-radius: 14px;
        border: none;
        background: linear-gradient(
            135deg,
            #2563EB,
            #7C3AED
        );
        color: white;
        font-size: 1rem;
        font-weight: 700;
        transition: 0.3s ease;
        box-shadow: 0 8px 20px rgba(37,99,235,0.25);
    }
    .stButton > button:hover {
        transform: translateY(-2px);
        opacity: 0.95;
    }
    /* METRIC STYLE */
    div[data-testid="metric-container"] {
        background: rgba(255,255,255,0.9);
        border-radius: 20px;
        padding: 1rem;
        border: 1px solid rgba(255,255,255,0.4);
        box-shadow: 0 8px 20px rgba(0,0,0,0.05);
    }
    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(
            to bottom,
            #111827,
            #1F2937
        );
    }
    section[data-testid="stSidebar"] * {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🌍 Trip Planner")
    st.divider()
    st.subheader("✨ Features")
    st.write("🌆 Smart City Search")
    st.write("🌤 Real-time Weather")
    st.write("🏨 Luxury Hotel Discovery")
    st.write("✈️ Flight Search")
    st.write("🗺 AI Trip Planning")
    st.write("📍 Interactive Maps")
    st.divider()
    st.success("Backend Connected")
    st.subheader("⚙️ Tech Stack")
    st.write("- FastAPI")
    st.write("- HTTPX")
    st.write("- Dependency Injection")
    st.write("- Streamlit")
    st.write("- Async APIs")

hero_container = st.container(border=True)
with hero_container:
    st.title("✈️ Trip Planner")
    st.write(
        """
        Discover destinations, explore cities,
        and plan unforgettable journeys with AI-powered travel intelligence.
        """
    )

st.write("")
search_col, button_col = st.columns([5, 1])
with search_col:
    city = st.text_input(
        "Search Destination",
        placeholder="Search cities like Dubai, Paris, Tokyo..."
    )
with button_col:
    st.write("")
    st.write("")
    search_clicked = st.button(
        "Search",
        use_container_width=True
    )

if search_clicked:
    if not city.strip():
        st.warning("Please enter a destination")
        st.stop()
    with st.spinner("🔍 Discovering destinations..."):
        try:
            response = requests.get(
                "http://127.0.0.1:8000/api/v1/travel/search-city",
                params={"query": city},
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    cities = data.get("data", [])
                    st.success(
                        f"✨ Found {len(cities)} destination(s)"
                    )

                    metric1, metric2, metric3 = st.columns(3)
                    metric1.metric(
                        "Results",
                        len(cities)
                    )
                    metric2.metric(
                        "Search",
                        city
                    )
                    metric3.metric(
                        "Status",
                        "Success"
                    )
                    st.divider()

                    for item in cities:
                        with st.container(border=True):
                            image_col, content_col = st.columns([1, 6])

                            with image_col:
                                st.image(
                                    "https://cdn-icons-png.flaticon.com/512/684/684908.png",
                                    width=55
                                )

                            with content_col:
                                st.subheader(
                                    f"📍 {item.get('display')}"
                                )
                                info_col1, info_col2 = st.columns(2)
                                with info_col1:
                                    st.caption("🌆 City")
                                    st.write(
                                        item.get("name")
                                    )
                                with info_col2:
                                    st.caption("🌍 Country")
                                    st.write(
                                        item.get("country")
                                    )
                                st.success(
                                    "Available for trip planning"
                                )
                        st.write("")
                else:
                    st.error(
                        data.get("message")
                    )
            else:
                st.error(
                    f"API Error: {response.status_code}"
                )

        except requests.exceptions.ConnectionError:
            st.error(
                "⚠️ Backend server is not running"
            )
        except Exception as e:
            st.error(
                f"Unexpected error: {str(e)}"
            )

st.divider()
st.caption(
    "🚀 Powered by FastAPI • HTTPX • Streamlit • Async APIs"
)