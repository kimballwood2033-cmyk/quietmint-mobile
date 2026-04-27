import streamlit as st
import pandas as pd
import altair as alt
import datetime as dt
from numeric_logic import calculate_autonomous_path # Theoretical backend

# -------------------------
# THE "GOLDEN RATIO" UI
# -------------------------
st.markdown("""
<style>
    /* Custom Theme: Obsidian & Mint */
    .stApp { background-color: #0B0E0D; color: #E8F3EF; }
    
    /* The Sanctuary Card */
    .sanctuary-card {
        background: linear-gradient(135deg, #1A2E26 0%, #0D1612 100%);
        border: 1px solid #2D4F44;
        padding: 40px;
        border-radius: 40px;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
        margin-bottom: 40px;
    }

    /* The Hero Amount */
    .hero-amount {
        font-family: 'Instrument Serif', serif;
        font-size: 100px;
        font-style: italic;
        background: linear-gradient(to right, #B4E8D1, #F5FAF8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        letter-spacing: -2px;
    }

    /* Vibe Buttons */
    .stButton>button {
        border-radius: 20px;
        border: 1px solid #2D4F44;
        background: transparent;
        color: #B4E8D1;
        transition: all 0.3s ease;
    }
    .stButton>button:hover {
        background: #2D4F44;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------
# CORE ENGINE: THE AUTONOMOUS PILOT
# -------------------------
def render_billion_dollar_app():
    # 1. THE STATUS BAR (Minimalist)
    col1, col2 = st.columns([4, 1])
    with col1:
        st.markdown("<h2 style='font-weight:300;'>Good afternoon, Alex.</h2>", unsafe_allow_html=True)
    with col2:
        st.markdown("<div style='text-align:right; opacity:0.5;'>PILOT ACTIVE 🟢</div>", unsafe_allow_html=True)

    # 2. THE WHISPER (Predictive & Affirming)
    st.markdown(f"""
        <div class="sanctuary-card">
            <p style="letter-spacing: 3px; font-size: 10px; opacity: 0.4;">STRATEGIC INSIGHT</p>
            <p style="font-size: 22px; line-height: 1.6; font-weight: 300;">
                "I’ve detected a <b>$140 surplus</b> from your friction categories this week. 
                I’ve autonomously diverted it to your <i>Tokyo Flight Fund</i>, moving your departure date up by <b>12 days</b>. 
                Everything is quiet. You are exactly where you need to be."
            </p>
        </div>
    """, unsafe_allow_html=True)

    # 3. THE HERO (Safe-to-Spend with Buffer)
    # Billion-dollar logic: We always hide 5% for "The Unknown"
    raw_balance = 1240.50
    safety_buffer = raw_balance * 0.05
    safe_to_spend = (raw_balance - safety_buffer) / 14 # Spend over next 2 weeks
    
    st.markdown("<p style='text-align:center; opacity:0.4; letter-spacing:4px; font-size:12px;'>SAFE TO SPEND TODAY</p>", unsafe_allow_html=True)
    st.markdown(f'<div class="hero-amount">${safe_to_spend:,.2d}</div>', unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center; opacity:0.3; font-size:11px;'>PROVEN PROTECTION: ${safety_buffer:,.2f} BUFFER RETAINED</p>", unsafe_allow_html=True)

    # 4. THE GROWTH GRAPH (Multi-Pace Projection)
    st.markdown("---")
    render_advanced_projections(raw_balance)

    # 5. THE "VIBE" FLOW (Redefining Transactions)
    st.markdown("<h3 style='font-weight:300; margin-top:40px;'>Identify Your Intent</h3>", unsafe_allow_html=True)
    v_col1, v_col2, v_col3 = st.columns(3)
    with v_col1:
        if st.button("🌱 GROWTH", use_container_width=True):
            st.toast("Contribution to future self recorded.")
    with v_col2:
        if st.button("✨ JOY", use_container_width=True):
            st.toast("The purpose of the sanctuary is living.")
    with v_col3:
        if st.button("🕯️ FRICTION", use_container_width=True):
            st.toast("Friction logged. AI will seek to optimize.")

def render_advanced_projections(balance):
    # This chart doesn't just show money; it shows "Freedom"
    months = pd.date_range(dt.date.today(), periods=12, freq="MS")
    df = pd.DataFrame({
        "Month": months.strftime("%b"),
        "Sanctuary": [balance + (i * 500) for i in range(12)],
        "Accelerator": [balance + (i * 750) for i in range(12)]
    }).melt("Month", var_name="Pace", value_name="Balance")

    chart = alt.Chart(df).mark_area(opacity=0.3, line=True).encode(
        x=alt.X('Month', sort=None),
        y=alt.Y('Balance', stack=None),
        color=alt.Color('Pace', scale=alt.Scale(range=['#2D4F44', '#B4E8D1'])),
        tooltip=['Month', 'Balance']
    ).properties(height=300, background='transparent')
    
    st.altair_chart(chart, use_container_width=True)

if __name__ == "__main__":
    render_billion_dollar_app()