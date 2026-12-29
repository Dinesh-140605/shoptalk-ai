import pandas as pd
import streamlit as st

from chat import answer
from database import run_query


# ========== 1. PAGE CONFIGURATION ==========

st.set_page_config(
    page_title="ShopTalk AI | Retail Intelligence",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)


def html(block):
    """Show HTML safely: joining the lines stops Markdown treating it as code."""
    one_line = " ".join(line.strip() for line in block.splitlines())
    st.markdown(one_line, unsafe_allow_html=True)



# ========== 2. CUSTOM DESIGN ==========

html("""
<style>

/* Main application background */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(
        135deg,
        #080D1A 0%,
        #10182B 55%,
        #111827 100%
    ) !important;
    color: #F1F5F9;
}

/* Header */
[data-testid="stHeader"] {
    background: transparent !important;
}

/* Main content */
.block-container {
    max-width: 1450px;
    padding-top: 3.5rem;
    padding-bottom: 3rem;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #0B1220 !important;
    border-right: 1px solid #243047;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

/* Text */
h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label {
    color: #CBD5E1;
}

/* Buttons */
.stButton > button {
    border: 1px solid #334155;
    border-radius: 12px;
    background: #172338;
    color: #E2E8F0;
    padding: 0.65rem 1rem;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #22D3EE;
    color: #22D3EE;
    background: #1B3045;
}

/* Chat input */
[data-testid="stChatInput"] {
    background: #172338 !important;
    border: 1px solid #334155 !important;
    border-radius: 16px !important;
    box-shadow: none !important;
}

[data-testid="stChatInput"] textarea {
    background: transparent !important;
    color: #F8FAFC !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    border: 1px solid #26364D;
    border-radius: 16px;
    background: #131E30;
    padding: 1rem;
    margin-bottom: 0.8rem;
}

/* Data tables */
[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 12px;
    overflow: hidden;
}

/* Expanders */
[data-testid="stExpander"] {
    border: 1px solid #334155;
    border-radius: 12px;
    background: #131E30;
}

/* Download button */
.stDownloadButton > button {
    background: linear-gradient(90deg, #0891B2, #6366F1);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

/* ==========================================
   BOTTOM CHAT AREA - UNIFORM NAVY BACKGROUND
========================================== */

[data-testid="stBottom"] {
    background: linear-gradient(
        135deg,
        #080D1A 0%,
        #10182B 55%,
        #111827 100%
    ) !important;

    border-top: 1px solid #26364D !important;
    box-shadow: none !important;
}

/* Bottom inner container */
[data-testid="stBottom"] > div {
    background: transparent !important;
}

/* Bottom chat wrapper */
[data-testid="stBottom"] [data-testid="stChatInput"] {
    background: #172338 !important;
    border: 1px solid #334155 !important;
    border-radius: 14px !important;
    box-shadow: none !important;
}

/* Remove extra bottom overlay */
[data-testid="stBottom"]::before {
    background: transparent !important;
}

/* Divider */
hr {
    border-color: #26364D;
}

/* Footer */
footer {
    visibility: hidden;
}

/* =========================================
   SHOP TALK - MATCH CHAT BOX WITH THEME
========================================= */

/* Overall bottom area */
[data-testid="stBottom"] {
    background: #0B1220 !important;
    border-top: 1px solid #26364D !important;
}

/* Main chat input box */
[data-testid="stChatInput"] {
    background: #10182B !important;
    background-color: #10182B !important;
    border: 1px solid #334155 !important;
    border-radius: 14px !important;
    box-shadow: none !important;
}

/* All internal wrappers */
[data-testid="stChatInput"] form,
[data-testid="stChatInput"] div,
[data-testid="stChatInput"] [data-baseweb="textarea"],
[data-testid="stChatInput"] [data-baseweb="base-input"] {
    background: #10182B !important;
    background-color: #10182B !important;
    box-shadow: none !important;
}

/* Actual input */
[data-testid="stChatInput"] textarea {
    background: #10182B !important;
    background-color: #10182B !important;
    color: #F8FAFC !important;
    border: none !important;
    box-shadow: none !important;
}

/* Placeholder */
[data-testid="stChatInput"] textarea::placeholder {
    color: #94A3B8 !important;
}

/* Focus border */
[data-testid="stChatInput"]:focus-within {
    border: 1px solid #22D3EE !important;
}

/* Bottom container transparency */
[data-testid="stBottom"] > div {
    background: transparent !important;
}


</style>
""")

# ========== 3. HEADER ==========

html("""
<div style="background:linear-gradient(110deg,#14243B,#182B48,#29245A);
            padding:28px 32px; border-radius:20px; border:1px solid #344563;
            margin-bottom:28px;">
    <div style="color:#22D3EE; font-size:12px; font-weight:700;
                letter-spacing:3px; margin-bottom:10px;">
        ✦ AI-POWERED RETAIL INTELLIGENCE
    </div>
    <div style="font-size:34px; font-weight:800; color:#F8FAFC; letter-spacing:-1px;">
        ShopTalk <span style="color:#22D3EE;">AI</span>
    </div>
    <div style="color:#CBD5E1; font-size:15px; margin-top:8px;">
        Your business data. Your questions. Intelligent answers.
    </div>
    <div style="display:inline-block; margin-top:18px; padding:6px 12px;
                border-radius:20px; background:#123B3D; color:#5EEAD4;
                font-size:11px; font-weight:700;">
        ● RUNS ON LOCAL AI
    </div>
</div>
""")


# ========== 4. DATABASE METRICS ==========

def one(sql):
    columns, rows = run_query(sql)
    return rows[0][0]


customers = one("SELECT COUNT(*) FROM customers")
orders = one("SELECT COUNT(*) FROM orders")
revenue = one(
    "SELECT SUM(quantity * unit_price) FROM order_items "
    "JOIN orders USING(order_id) WHERE status = 'delivered'"
) or 0

metric_cards = [
    ("👥", "TOTAL CUSTOMERS", f"{customers:,}", "#22D3EE"),
    ("📦", "TOTAL ORDERS", f"{orders:,}", "#A78BFA"),
    ("💰", "DELIVERED REVENUE", f"₹{revenue:,.0f}", "#34D399"),
]

for column, (icon, label, value, accent) in zip(st.columns(3), metric_cards):
    with column:
        html(f"""
        <div style="background:linear-gradient(145deg,#162338,#111B2D);
                    border:1px solid #293B54; border-left:4px solid {accent};
                    padding:20px; border-radius:16px; min-height:130px;">
            <div style="font-size:25px;">{icon}</div>
            <div style="color:#94A3B8; font-size:11px; font-weight:700;
                        letter-spacing:1.5px; margin-top:10px;">{label}</div>
            <div style="color:#F8FAFC; font-size:27px; font-weight:800;
                        margin-top:5px;">{value}</div>
        </div>
        """)

html("<br>")


# ========== 5. SESSION STATE ==========

st.session_state.setdefault("history", [])
st.session_state.setdefault("chat", [])


# ========== 6. SIDEBAR ==========

clicked = None

with st.sidebar:
    html("""
    <div style="padding:8px 0 20px 0;">
        <div style="font-size:23px; font-weight:800; color:#F8FAFC;">🛍️ ShopTalk</div>
        <div style="color:#22D3EE; font-size:10px; letter-spacing:2px; font-weight:700;">
            INTELLIGENCE STUDIO
        </div>
    </div>
    """)

    st.divider()
    st.markdown("### ✦ QUICK QUESTIONS")

    samples = [
        "How many orders came from Chennai?",
        "Top 5 products by revenue",
        "Show orders by status",
        "What is our profit?",
    ]
    for i, sample in enumerate(samples):
        if st.button(sample, key=f"sample_{i}", width="stretch"):
            clicked = sample

    st.divider()
    st.markdown("### ⚙️ WORKSPACE")

    html("""
    <div style="background:#172338; padding:13px; border-radius:12px;
                border:1px solid #334155;">
        <div style="color:#5EEAD4; font-weight:700; font-size:12px;">● AI ENGINE</div>
        <div style="color:#CBD5E1; font-size:12px; margin-top:5px;">Qwen 2.5 Coder 3B</div>
        <div style="color:#94A3B8; font-size:11px;">Powered by Ollama</div>
    </div>
    """)

    st.write("")

    if st.button("🗑️ Clear conversation", width="stretch"):
        st.session_state.history = []
        st.session_state.chat = []
        st.rerun()

    html("""
    <div style="padding-top:25px; color:#64748B; font-size:11px;">
        ShopTalk AI · Local Database Assistant
        <br>Built with Python · SQLite · Streamlit
    </div>
    """)


# ========== 7. CHAT HEADING ==========

html("""
<div style="margin-bottom:15px;">
    <div style="color:#22D3EE; font-size:11px; font-weight:700; letter-spacing:2px;">
        INTELLIGENT ASSISTANT
    </div>
    <div style="color:#F8FAFC; font-size:23px; font-weight:750; margin-top:5px;">
        Ask your business anything.
    </div>
    <div style="color:#94A3B8; font-size:13px; margin-top:5px;">
        Ask in natural English. No SQL knowledge required.
    </div>
</div>
""")


# ========== 8. QUESTION INPUT AND PROCESSING ==========

question = st.chat_input(
    "💬  Ask about your customers, orders, products or revenue..."
) or clicked

if question:
    with st.spinner("✦ Analysing your question with local AI..."):
        result = answer(question, st.session_state.history)
    st.session_state.chat.append((question, result))


# ========== 9. WELCOME SCREEN ==========

if not st.session_state.chat:
    html("""
    <div style="background:#131E30; border:1px solid #293B54; border-radius:16px;
                padding:24px; margin:15px 0;">
        <div style="font-size:32px;">🤖</div>
        <div style="font-size:18px; color:#F8FAFC; font-weight:700; margin-top:10px;">
            Hello! I'm your ShopTalk AI assistant.
        </div>
        <div style="color:#94A3B8; font-size:13px; margin-top:8px;">
            I can analyse customers, orders, products and revenue.
            Ask me a question to get started.
        </div>
    </div>
    """)


# ========== 10. CHAT HISTORY ==========

for i, (q, r) in enumerate(st.session_state.chat):
    st.chat_message("user", avatar="🧑‍💼").write(q)

    with st.chat_message("assistant", avatar="🤖"):
        st.markdown("**ShopTalk AI**")
        st.write(r["text"])

        if "sql" in r:
            df = pd.DataFrame(r["rows"], columns=r["columns"])

            st.markdown("#### 📊 Query Results")
            st.dataframe(df, hide_index=True, width="stretch")

            if (len(df) > 1 and df.shape[1] == 2
                    and pd.api.types.is_numeric_dtype(df.iloc[:, 1])):
                st.markdown("#### 📈 Data Visualization")
                st.bar_chart(df.set_index(df.columns[0]))

            with st.expander("⚙️ View generated SQL"):
                st.code(r["sql"], language="sql")

            st.download_button(
                label="⬇️ Export results as CSV",
                data=df.to_csv(index=False),
                file_name="shoptalk_results.csv",
                mime="text/csv",
                key=f"download_{i}",
            )


# ========== 11. FOOTER ==========

html("""
<br>
<div style="border-top:1px solid #293B54; padding-top:15px; text-align:center;
            color:#64748B; font-size:11px;">
    SHOP TALK AI · RETAIL INTELLIGENCE PLATFORM
    <br>Local AI · Read-Only Database · Intelligent Analytics
</div>
""")