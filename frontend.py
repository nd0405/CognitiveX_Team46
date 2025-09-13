import streamlit as st
import pandas as pd
import numpy as np
import altair as alt
import requests

# Backend URL (replace with Device 1 IP)
BACKEND_URL = "http://172.18.35.209:8000/chat"  # 👈 update with actual backend IP

st.set_page_config(page_title="Frontend Demo", layout="wide")

# --- Custom Styles (Dark Mode) ---
st.markdown(
    """
    <style>
        .stApp {
            background-color: black;
            color: white;
        }
        h1, h2, h3, h4, h5, h6, p, span, label {
            color: white !important;
        }
        section[data-testid="stSidebar"] {
            background-color: #111 !important;
        }
        section[data-testid="stSidebar"] * {
            color: white !important;
        }
        /* Chatbot message boxes */
        .chat-bot {
            background-color: #222;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 5px;
            color: #00ffcc;
        }
        .chat-user {
            background-color: #444;
            padding: 10px;
            border-radius: 10px;
            margin-bottom: 5px;
            color: #ffffff;
            text-align: right;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# --- Initialize Session State ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# --- LOGIN LOGIC ---
def login_page():
    st.title("🔐 Login Page")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        valid_users = {
            "demo@example.com": "1234",
            "test@example.com": "abcd",
            "finance@assistant.com": "pass123"
        }

        if email in valid_users and password == valid_users[email]:
            st.session_state.logged_in = True
            st.session_state.user = email
            st.success(f"✅ Login successful! Welcome {email}")
            st.rerun()
        else:
            st.error("❌ Invalid email or password")

# --- MAIN APP ---
def main_app():
    with st.sidebar:
        st.image("https://upload.wikimedia.org/wikipedia/commons/a/a7/React-icon.svg", width=100)
        st.title("📌 Navigation")
        page = st.radio(
            "Go to",
            [
                "Home", "Dashboard", "Profile",
                "Investments Suggestions", "Tax Assistance", "Recommendations", "Analysis",
                "Logout"
            ]
        )

    # --- HOME PAGE ---
    if page == "Home":
        st.title("🌐 SMART FINANCE ASSISTANT")
        st.subheader("What’s in your mind today?")

        st.subheader("💬 Chatbot Interface")

        if "messages" not in st.session_state:
            st.session_state["messages"] = [{"role": "bot", "text": "🤖 Hello! I'm your chatbot."}]

        for msg in st.session_state["messages"]:
            if msg["role"] == "bot":
                st.markdown(f"<div class='chat-bot'>🤖 {msg['text']}</div>", unsafe_allow_html=True)
            else:
                st.markdown(f"<div class='chat-user'>🧑 {msg['text']}</div>", unsafe_allow_html=True)

        user_message = st.text_input("Type a message...")

        if st.button("Send") and user_message:
            st.session_state["messages"].append({"role": "user", "text": user_message})
            try:
                response = requests.post(BACKEND_URL, json={"text": user_message})
                bot_reply = response.json().get("reply", "⚠️ Backend error, try again.")
            except Exception as e:
                bot_reply = f"❌ Could not reach backend: {e}"

            st.session_state["messages"].append({"role": "bot", "text": bot_reply})
            st.rerun()

    # --- DASHBOARD PAGE ---
    elif page == "Dashboard":
        st.title("📊 Dashboard / Analytics")
        st.write("Here’s a sample chatbot usage chart:")

        df = pd.DataFrame({
            "Day": pd.date_range("2025-01-01", periods=7),
            "Messages": np.random.randint(5, 30, size=7)
        })

        chart = alt.Chart(df).mark_bar(color="#00ffcc").encode(
            x="Day",
            y="Messages"
        )
        st.altair_chart(chart, use_container_width=True)

    # --- PROFILE PAGE ---
    elif page == "Profile":
        st.title("👤 Profile / Settings Page")
        st.text_input("Username", "demo_user")
        st.text_input("Email", st.session_state.user)
        st.text_input("Change Password", type="password")
        st.selectbox("Theme", ["Light", "Dark"])
        st.button("Save Settings")

    # --- INVESTMENTS SUGGESTIONS PAGE ---
    elif page == "Investments Suggestions":
        st.title("💹 Investment Suggestions")
        st.write("Here are some smart investment options you could explore:")
        st.markdown("- 📈 *Stocks*: Diversify across sectors")
        st.markdown("- 🏦 *Mutual Funds*: Long-term stable growth")
        st.markdown("- 🪙 *Crypto*: High risk, high reward")
        st.markdown("- 🏠 *Real Estate*: Long-term wealth creation")

    # --- TAX ASSISTANCE PAGE ---
    elif page == "Tax Assistance":
        st.title("💰 Tax Assistance")
        st.write("Quick tax saving tips:")
        st.markdown("- 📑 Invest under *80C* for deductions")
        st.markdown("- 🏥 Health insurance under *80D*")
        st.markdown("- 🎓 Education loan interest under *80E*")
        st.markdown("- 🏠 Home loan interest under *24(b)*")

    # --- RECOMMENDATIONS PAGE ---
    elif page == "Recommendations":
        st.title("⭐ Personalized Recommendations")
        st.markdown("- Automate your savings 📊")
        st.markdown("- Keep an emergency fund 💵")
        st.markdown("- Track expenses with a budgeting app 📱")
        st.markdown("- Rebalance your portfolio every 6 months 🔄")

    # --- ANALYSIS PAGE ---
    elif page == "Analysis":
        st.title("📈 Financial Analysis")
        df = pd.DataFrame({
            "Category": ["Income", "Expenses", "Investments", "Savings"],
            "Amount": [5000, 3000, 1200, 800]
        })
        chart = alt.Chart(df).mark_bar(color="#ffaa00").encode(
            x="Category",
            y="Amount"
        )
        st.altair_chart(chart, use_container_width=True)

    # --- LOGOUT PAGE ---
    elif page == "Logout":
        st.session_state.logged_in = False
        st.success("✅ You have been logged out.")
        st.rerun()
 
# --- ROUTING ---
if not st.session_state.logged_in:
    login_page()
else:
    main_app()