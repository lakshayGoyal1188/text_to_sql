import streamlit as st
from core.pipeline import ask

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Text-to-SQL",
    page_icon="🛢️",
    layout="centered",
)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600;700&family=Syne:wght@400;700;800&display=swap');

/* ── Root ── */
:root {
    --bg:        #0d0f12;
    --surface:   #13161b;
    --border:    #1f2430;
    --accent:    #00e5ff;
    --accent2:   #7b61ff;
    --text:      #e2e8f0;
    --muted:     #4a5568;
    --success:   #00c896;
    --error:     #ff4d6a;
}

html, body, [data-testid="stAppViewContainer"] {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: 'Syne', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stToolbar"] { display: none; }
.block-container { padding: 2.5rem 1.5rem 4rem !important; max-width: 780px; }

/* ── Header ── */
.app-header {
    display: flex;
    align-items: center;
    gap: 14px;
    margin-bottom: 2.5rem;
    padding-bottom: 1.5rem;
    border-bottom: 1px solid var(--border);
}
.app-icon {
    width: 42px; height: 42px;
    background: linear-gradient(135deg, var(--accent2), var(--accent));
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; flex-shrink: 0;
}
.app-title { font-size: 1.45rem; font-weight: 800; letter-spacing: -0.02em; color: var(--text); }
.app-sub   { font-size: 0.78rem; color: var(--muted); font-family: 'JetBrains Mono', monospace; margin-top: 2px; }

/* ── Badge strip ── */
.badge-row { display: flex; gap: 8px; margin-bottom: 1.8rem; flex-wrap: wrap; }
.badge {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem; font-weight: 600;
    padding: 4px 10px; border-radius: 4px;
    border: 1px solid var(--border);
    color: var(--muted); background: var(--surface);
    letter-spacing: 0.05em;
}
.badge.on { color: var(--success); border-color: var(--success); background: rgba(0,200,150,0.07); }

/* ── Input label ── */
.input-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.1em;
    margin-bottom: 6px;
}

/* ── Streamlit text_input override ── */
[data-testid="stTextInput"] input {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.95rem !important;
    padding: 14px 16px !important;
    transition: border-color 0.2s;
}
[data-testid="stTextInput"] input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(0,229,255,0.08) !important;
    outline: none !important;
}
[data-testid="stTextInput"] label { display: none !important; }

/* ── Button ── */
[data-testid="stButton"] button {
    background: linear-gradient(135deg, var(--accent2), var(--accent)) !important;
    color: #0d0f12 !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.04em !important;
    padding: 10px 28px !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.15s !important;
    width: 100% !important;
    margin-top: 10px !important;
}
[data-testid="stButton"] button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

/* ── Result box ── */
.result-wrapper { margin-top: 2rem; }
.result-header {
    display: flex; align-items: center; gap: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem; color: var(--muted);
    text-transform: uppercase; letter-spacing: 0.1em;
    margin-bottom: 8px;
}
.result-dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--success);
    box-shadow: 0 0 6px var(--success);
}
.result-dot.err { background: var(--error); box-shadow: 0 0 6px var(--error); }

.result-box {
    background: var(--surface);
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent);
    border-radius: 8px;
    padding: 18px 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.88rem;
    line-height: 1.7;
    color: var(--text);
    white-space: pre-wrap;
    word-break: break-word;
    overflow-x: auto;
}
.result-box.err { border-left-color: var(--error); }

/* ── SQL highlight box ── */
.sql-box {
    background: #0a0c10;
    border: 1px solid var(--border);
    border-left: 3px solid var(--accent2);
    border-radius: 8px;
    padding: 16px 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    line-height: 1.65;
    color: #a9c0e8;
    white-space: pre-wrap;
    margin-top: 1.2rem;
}

/* ── Divider ── */
.divider {
    border: none; border-top: 1px solid var(--border);
    margin: 2rem 0;
}

/* ── Footer ── */
.footer {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem; color: var(--muted);
    text-align: center; margin-top: 3rem;
    letter-spacing: 0.05em;
}

/* hide streamlit default elements */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Header ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="app-header">
    <div class="app-icon">🛢️</div>
    <div>
        <div class="app-title">Text → SQL</div>
        <div class="app-sub">mistral · mysql · ollama</div>
    </div>
</div>
<div class="badge-row">
    <span class="badge on">● MISTRAL ONLINE</span>
    <span class="badge on">● MYSQL CONNECTED</span>
    <span class="badge">OLLAMA LOCAL</span>
</div>
""", unsafe_allow_html=True)

# ── Input ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="input-label">Natural Language Query</div>', unsafe_allow_html=True)
question = st.text_input(
    label="query",
    placeholder="e.g.  give me all sales from last month",
    label_visibility="collapsed",
)
run = st.button("⚡ Generate & Run SQL")

# ── Logic ──────────────────────────────────────────────────────────────────────
if run:
    if not question.strip():
        st.markdown("""
        <div class="result-wrapper">
            <div class="result-header"><span class="result-dot err"></span>Input Required</div>
            <div class="result-box err">Please enter a question before running.</div>
        </div>""", unsafe_allow_html=True)
    else:
        with st.spinner(""):
            st.markdown("""
            <div style="font-family:'JetBrains Mono',monospace;font-size:0.8rem;
                        color:#4a5568;margin:12px 0 4px;">
                ▸ generating sql &nbsp;▸ executing query ...
            </div>""", unsafe_allow_html=True)
            result = ask(question)

        is_error = isinstance(result, str) and (
            "error" in result.lower() or "fail" in result.lower() or "exception" in result.lower()
        )

        dot_class  = "err" if is_error else ""
        box_class  = "err" if is_error else ""
        label_text = "Error" if is_error else "Result"

        st.markdown(f"""
        <div class="result-wrapper">
            <div class="result-header">
                <span class="result-dot {dot_class}"></span>{label_text}
            </div>
            <div class="result-box {box_class}">{result}</div>
        </div>
        """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown('<hr class="divider"><div class="footer">text-to-sql · local inference · no data leaves your machine</div>', unsafe_allow_html=True)