import json
import urllib.request
import urllib.error
import streamlit as st
import pandas as pd

# ------------------------------------------------
# Configure Streamlit page
# ------------------------------------------------
st.set_page_config(
    page_title="FinGuide - Your Personal Finance Assistant",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------------------------------
# Utilities
# ------------------------------------------------
def rerun():
    """Compat rerun for all Streamlit versions."""
    try:
        st.rerun()
    except Exception:
        try:
            st.experimental_rerun()
        except Exception:
            pass

def backend_post(url: str, payload: dict, timeout: int = 30):
    """
    Safe backend POST.
    - Uses requests if available.
    - Otherwise returns None (so the app falls back gracefully).
    """
    try:
        import requests  # optional dependency
        resp = requests.post(url, json=payload, timeout=timeout)
        if resp.status_code == 200:
            return resp.json().get("response")
        return None
    except Exception:
        # Fallback path without requests (or on failure)
        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(
                url, data=data, headers={"Content-Type": "application/json"}, method="POST"
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read().decode("utf-8")
                try:
                    return json.loads(body).get("response")
                except Exception:
                    return None
        except Exception:
            return None

# ------------------------------------------------
# Custom CSS for better UI
# ------------------------------------------------
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        margin-bottom: 2rem;
        text-align: center;
        color: white;
    }
    .metric-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #007bff;
        margin: 0.5rem 0;
    }
    .advice-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    .chat-message {
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
    }
    .user-message {
        background-color: #e3f2fd;
        margin-left: 2rem;
    }
    .bot-message {
        background-color: #f1f8e9;
        margin-right: 2rem;
    }
</style>
""", unsafe_allow_html=True)

# ------------------------------------------------
# Helper: fallback responses
# ------------------------------------------------
def generate_fallback_response(user_input, profile):
    """Generate fallback responses when backend is unavailable"""
    income = profile.get("monthly_income", 0)
    expenses = profile.get("monthly_expenses", 0)
    savings = income - expenses
    age = profile.get("age", 30)
    risk_tolerance = profile.get("risk_tolerance", "Moderate")
    goals = profile.get("goals", [])

    risk_level = (risk_tolerance.split()[0] if isinstance(risk_tolerance, str) and risk_tolerance else "Moderate")
    user_input_lower = (user_input or "").lower()

    if any(word in user_input_lower for word in ["budget", "budgeting", "plan"]):
        savings_rate = (savings / income * 100) if income > 0 else 0
        return f"""
Great question about budgeting! Based on your profile:

📊 *Your Current Situation:*
- Monthly Income: ₹{income:,}
- Monthly Expenses: ₹{expenses:,}
- Monthly Savings: ₹{savings:,}
- Savings Rate: {savings_rate:.1f}%

💡 *50/30/20 Rule (guide):*
- Needs (50%): ₹{income*0.5:,.0f}
- Wants (30%): ₹{income*0.3:,.0f}
- Savings (20%): ₹{income*0.2:,.0f}
"""
    elif any(word in user_input_lower for word in ["tax", 'taxes', "80c", "saving"]):
        est_annual = income * 12
        return f"""
Let me help you with tax optimization!

💰 *Tax Saving Options (Section 80C - ₹1.5L limit):*
- PPF, ELSS, EPF, NSC, Tax-saving FD
- 80D: Health Insurance
- 80CCD(1B): NPS extra ₹50K

For your annual income ₹{est_annual:,},
potential tax savings up to ~₹46,800 (approx., slab dependent).
"""
    elif any(word in user_input_lower for word in ["invest", "investment", "sip", "mutual fund"]):
        equity = max(0, min(100, 100 - age))
        debt = 100 - equity
        sip = max(0, min(5000, savings // 2))
        return f"""
Perfect! Let's get you started with investing as a *{risk_level}* investor.

🎯 Suggested Allocation:
- Equity: {equity}%
- Debt: {debt}%

Start a SIP of ~₹{sip:,}/month in a broad *Nifty 50* index fund.
Add a short-duration *debt fund* for stability.
"""
    elif any(word in user_input_lower for word in ["emergency", "fund", "savings"]):
        target6 = expenses * 6
        target12 = expenses * 12
        months6 = (target6 / savings) if savings > 0 else float("inf")
        months12 = (target12 / savings) if savings > 0 else float("inf")
        months6_txt = f"{months6:.1f} months" if months6 != float("inf") else "—"
        months12_txt = f"{months12:.1f} months" if months12 != float("inf") else "—"
        return f"""
Emergency funds are crucial!

🚨 *Target:* ₹{target6:,} – ₹{target12:,} (6–12 months expenses)
💵 Current monthly savings: ₹{savings:,}

⏱ Timeline (est.):
- 6 months fund: {months6_txt}
- 12 months fund: {months12_txt}

Keep the fund in a high-interest savings account or liquid fund.
"""
    else:
        interest = ", ".join(goals) if goals else "Building wealth"
        return f"""
Hi there! I'm FinGuide, your personal finance assistant! 👋

I see from your profile:
- Monthly savings potential: ₹{savings:,}
- You're interested in: {interest}
- Risk profile: {risk_level}

I can help with budgeting, investments, tax planning, and goal setting.
What would you like to explore today?
"""

# ------------------------------------------------
# Initialize session state
# ------------------------------------------------
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []
if 'user_profile' not in st.session_state:
    st.session_state.user_profile = {}
if 'backend_url' not in st.session_state:
    st.session_state.backend_url = "http://localhost:8000"  # Change for deployment

# ------------------------------------------------
# Header
# ------------------------------------------------
st.markdown("""
<div class="main-header">
    <h1>🏦 FinGuide</h1>
    <p>Your Intelligent Personal Finance Assistant</p>
    <p>Get personalized advice on savings, taxes, and investments</p>
</div>
""", unsafe_allow_html=True)

# ------------------------------------------------
# Sidebar for user profile
# ------------------------------------------------
with st.sidebar:
    st.header("👤 Your Profile")

    st.subheader("Basic Info")
    age = st.slider("Age", 18, 80, 30)
    monthly_income = st.number_input("Monthly Income (₹)", min_value=0, value=50000, step=1000)
    monthly_expenses = st.number_input("Monthly Expenses (₹)", min_value=0, value=35000, step=1000)

    st.subheader("Financial Goals")
    goals = st.multiselect(
        "Select your goals:",
        ["Emergency Fund", "Child Education", "Retirement", "Home Purchase",
         "Vacation", "Wedding", "Car Purchase", "Debt Repayment"]
    )

    st.subheader("Investment Profile")
    risk_tolerance = st.selectbox(
        "Risk Tolerance",
        ["Conservative (Low Risk)", "Moderate (Medium Risk)", "Aggressive (High Risk)"]
    )

    investment_experience = st.selectbox(
        "Investment Experience",
        ["Beginner", "Intermediate", "Advanced"]
    )

    employment_type = st.selectbox(
        "Employment Type",
        ["Salaried", "Self-Employed", "Business Owner", "Retired"]
    )

    if st.button("Update Profile"):
        st.session_state.user_profile = {
            "age": int(age),
            "monthly_income": int(monthly_income),
            "monthly_expenses": int(monthly_expenses),
            "goals": goals,
            "risk_tolerance": risk_tolerance,
            "investment_experience": investment_experience,
            "employment_type": employment_type
        }
        st.success("Profile updated!")

# ------------------------------------------------
# Main content area
# ------------------------------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.header("💬 Chat with FinGuide")

    chat_container = st.container()

    with chat_container:
        for message in st.session_state.chat_history:
            if message["role"] == "user":
                st.markdown(
                    f"<div class='chat-message user-message'><strong>You:</strong> {message['content']}</div>",
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    f"<div class='chat-message bot-message'><strong>FinGuide:</strong> {message['content']}</div>",
                    unsafe_allow_html=True
                )

    user_input = st.text_input("Ask me anything about your finances:", key="chat_input")

    col_send, col_clear = st.columns([1, 4])
    with col_send:
        send_button = st.button("Send")
    with col_clear:
        if st.button("Clear Chat"):
            st.session_state.chat_history = []
            rerun()

    if send_button and user_input:
        st.session_state.chat_history.append({"role": "user", "content": user_input})

        payload = {"message": user_input, "user_profile": st.session_state.user_profile}
        with st.spinner("FinGuide is thinking..."):
            bot_response = backend_post(f"{st.session_state.backend_url}/chat", payload, timeout=30)

        if not bot_response:
            bot_response = generate_fallback_response(user_input, st.session_state.user_profile)

        st.session_state.chat_history.append({"role": "bot", "content": bot_response})
        rerun()

with col2:
    st.header("📊 Financial Dashboard")

    if st.session_state.user_profile:
        profile = st.session_state.user_profile

        income = int(profile.get("monthly_income", 0))
        expenses = int(profile.get("monthly_expenses", 0))
        monthly_savings = income - expenses
        savings_rate = (monthly_savings / income * 100) if income > 0 else 0.0

        st.markdown("### 📈 Your Financial Health")

        st.markdown(
            f"<div class='metric-card'><h4>💵 Monthly Savings</h4><h2>₹{monthly_savings:,.0f}</h2></div>",
            unsafe_allow_html=True
        )
        st.markdown(
            f"<div class='metric-card'><h4>📊 Savings Rate</h4><h2>{savings_rate:.1f}%</h2></div>",
            unsafe_allow_html=True
        )

        # Budget breakdown (no external libs)
        if income > 0:
            budget_df = pd.DataFrame(
                {"Amount": [expenses, max(0, monthly_savings)]},
                index=pd.Index(["Expenses", "Savings"], name="Category")
            )
            st.markdown("#### Monthly Budget Breakdown")
            st.bar_chart(budget_df, use_container_width=True)

        st.markdown("### 💡 Quick Tips")
        if savings_rate < 20:
            st.warning("💡 Try to save at least 20% of your income for a healthy financial future!")
        elif savings_rate < 30:
            st.info("💡 Great start! Consider increasing your savings rate to 30% for faster goal achievement.")
        else:
            st.success("💡 Excellent savings rate! You're on track for strong financial health.")

        if profile.get("goals"):
            st.markdown("### 🎯 Goal Progress")
            for goal in profile.get("goals", [])[:3]:
                progress = min(100, max(0, (max(0, monthly_savings) * 12) / 100000 * 20))
                st.write(f"{goal}: {progress:.0f}% complete")
                st.progress(progress / 100)

# ------------------------------------------------
# Quick action buttons
# ------------------------------------------------
st.markdown("### 🚀 Quick Actions")
qa1, qa2, qa3, qa4 = st.columns(4)

with qa1:
    if st.button("💰 Budget Planning"):
        st.session_state.chat_history.append({"role": "user", "content": "Help me create a budget plan"})
        rerun()

with qa2:
    if st.button("💸 Tax Saving"):
        st.session_state.chat_history.append({"role": "user", "content": "What are the best tax saving options for me?"})
        rerun()

with qa3:
    if st.button("📈 Investment Guide"):
        st.session_state.chat_history.append({"role": "user", "content": "I want to start investing. Where should I begin?"})
        rerun()

with qa4:
    if st.button("🎯 Goal Setting"):
        st.session_state.chat_history.append({"role": "user", "content": "Help me set and plan for my financial goals"})
        rerun()
