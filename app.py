import streamlit as st
from groq import Groq
import re
import json
import os
import io
from datetime import datetime

st.set_page_config(page_title="NEXUS AI Assistant", page_icon="⚕️", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Space+Mono:ital,wght@0,400;0,700;1,400&family=Inter:wght@300;400;500&display=swap');
:root {
  --bg-primary:#050a0f;--bg-secondary:#0a1520;--bg-card:#0d1b2a;
  --accent-cyan:#00d4ff;--accent-green:#00ff88;--accent-amber:#ffb800;
  --accent-red:#ff4060;--accent-purple:#9b5de5;
  --text-primary:#e8f4f8;--text-muted:#5a7a8a;--border:#1a3040;
  --glow-cyan:0 0 20px rgba(0,212,255,0.3);
}
html,body,[class*="css"]{font-family:'Inter',sans-serif;background-color:var(--bg-primary)!important;color:var(--text-primary)!important;}
.stApp{background:linear-gradient(rgba(0,212,255,0.03) 1px,transparent 1px),linear-gradient(90deg,rgba(0,212,255,0.03) 1px,transparent 1px),var(--bg-primary)!important;background-size:40px 40px!important;animation:gridScroll 20s linear infinite;}
@keyframes gridScroll{0%{background-position:0 0,0 0}100%{background-position:0 40px,40px 0}}
#MainMenu,footer,header{visibility:hidden;}
.block-container{padding:1rem 2rem 2rem 2rem!important;max-width:100%!important;}
[data-testid="stSidebar"]{background:var(--bg-secondary)!important;border-right:1px solid var(--border)!important;}
[data-testid="stSidebar"]::before{content:'';position:absolute;top:0;left:0;right:0;height:3px;background:linear-gradient(90deg,var(--accent-cyan),var(--accent-green),var(--accent-purple));}
.nexus-header{text-align:center;padding:1.5rem 0 1.5rem;}
.nexus-logo{font-family:'Syne',sans-serif;font-weight:800;font-size:2rem;letter-spacing:0.25em;background:linear-gradient(135deg,var(--accent-cyan),var(--accent-green));-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;display:block;}
.nexus-sub{font-family:'Space Mono',monospace;font-size:0.6rem;color:var(--text-muted);letter-spacing:0.3em;margin-top:0.3rem;}
.nexus-divider{height:1px;background:linear-gradient(90deg,transparent,var(--accent-cyan),transparent);margin:0.8rem auto;width:80%;}
.mode-label{font-family:'Space Mono',monospace;font-size:0.65rem;color:var(--text-muted);letter-spacing:0.2em;text-transform:uppercase;margin-bottom:0.5rem;}
[data-testid="stRadio"]>div{gap:0.4rem!important;flex-direction:column!important;}
[data-testid="stRadio"] label{background:var(--bg-card)!important;border:1px solid var(--border)!important;border-radius:8px!important;padding:0.55rem 0.9rem!important;font-family:'Space Mono',monospace!important;font-size:0.75rem!important;color:var(--text-primary)!important;transition:all 0.2s;}
[data-testid="stRadio"] label:hover{border-color:var(--accent-cyan)!important;}
[data-testid="stTextInput"] input{background:var(--bg-card)!important;border:1px solid var(--border)!important;border-radius:8px!important;color:var(--text-primary)!important;font-family:'Space Mono',monospace!important;font-size:0.78rem!important;}
[data-testid="stTextInput"] input:focus{border-color:var(--accent-cyan)!important;box-shadow:var(--glow-cyan)!important;}
[data-testid="stTextInput"] label{font-family:'Space Mono',monospace!important;font-size:0.65rem!important;color:var(--text-muted)!important;}
.status-badge{display:inline-flex;align-items:center;gap:0.4rem;padding:0.3rem 0.8rem;border-radius:20px;font-family:'Space Mono',monospace;font-size:0.62rem;letter-spacing:0.15em;margin:0.4rem 0;}
.status-online{background:rgba(0,255,136,0.1);border:1px solid var(--accent-green);color:var(--accent-green);}
.status-offline{background:rgba(255,64,96,0.1);border:1px solid var(--accent-red);color:var(--accent-red);}
.status-dot{width:6px;height:6px;border-radius:50%;background:currentColor;animation:pulse 1.5s ease-in-out infinite;}
@keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:0.5;transform:scale(0.8)}}
.mode-indicator{display:flex;align-items:center;gap:0.6rem;padding:0.45rem 0.8rem;border-radius:8px;margin-bottom:1rem;font-family:'Space Mono',monospace;font-size:0.7rem;font-weight:700;letter-spacing:0.1em;}
.mode-medical{background:rgba(255,64,96,0.1);border:1px solid var(--accent-red);color:var(--accent-red);}
.mode-coding{background:rgba(0,212,255,0.1);border:1px solid var(--accent-cyan);color:var(--accent-cyan);}
.mode-summarize{background:rgba(255,184,0,0.1);border:1px solid var(--accent-amber);color:var(--accent-amber);}
.mode-general{background:rgba(155,93,229,0.1);border:1px solid var(--accent-purple);color:var(--accent-purple);}
.chat-container{display:flex;flex-direction:column;gap:1.1rem;padding:0.5rem 0;max-height:52vh;overflow-y:auto;scrollbar-width:thin;scrollbar-color:var(--border) transparent;}
.chat-container::-webkit-scrollbar{width:4px;}
.chat-container::-webkit-scrollbar-thumb{background:var(--border);border-radius:2px;}
.msg-row{display:flex;gap:0.8rem;align-items:flex-start;animation:msgIn 0.3s ease-out;}
@keyframes msgIn{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:translateY(0)}}
.msg-row.user{flex-direction:row-reverse;}
.msg-avatar{width:32px;height:32px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:0.8rem;flex-shrink:0;font-weight:700;}
.avatar-user{background:linear-gradient(135deg,var(--accent-cyan),var(--accent-purple));}
.avatar-ai{background:linear-gradient(135deg,var(--accent-green),var(--accent-cyan));}
.msg-bubble{max-width:75%;padding:0.8rem 1rem;border-radius:12px;font-size:0.87rem;line-height:1.65;}
.bubble-user{background:linear-gradient(135deg,rgba(0,212,255,0.1),rgba(155,93,229,0.07));border:1px solid rgba(0,212,255,0.22);border-top-right-radius:3px;}
.bubble-ai{background:var(--bg-card);border:1px solid var(--border);border-top-left-radius:3px;}
.bubble-ai.medical{border-left:3px solid var(--accent-red);}
.bubble-ai.coding{border-left:3px solid var(--accent-cyan);}
.bubble-ai.summarize{border-left:3px solid var(--accent-amber);}
.bubble-ai.general{border-left:3px solid var(--accent-purple);}
.msg-meta{font-family:'Space Mono',monospace;font-size:0.58rem;color:var(--text-muted);margin-top:0.3rem;}
.msg-bubble pre{background:#060e18!important;border:1px solid var(--border);border-radius:6px;padding:0.8rem;overflow-x:auto;font-family:'Space Mono',monospace;font-size:0.76rem;margin:0.5rem 0 0;}
.msg-bubble code{font-family:'Space Mono',monospace;background:rgba(0,212,255,0.08);border-radius:3px;padding:0.1em 0.3em;font-size:0.82em;color:var(--accent-cyan);}
[data-testid="stTextArea"] textarea{background:var(--bg-card)!important;border:1px solid var(--border)!important;border-radius:12px!important;color:var(--text-primary)!important;font-family:'Inter',sans-serif!important;font-size:0.87rem!important;resize:none!important;padding:0.85rem 1rem!important;}
[data-testid="stTextArea"] textarea:focus{border-color:var(--accent-cyan)!important;box-shadow:var(--glow-cyan)!important;}
[data-testid="stTextArea"] label{display:none!important;}
.stButton>button{font-family:'Space Mono',monospace!important;font-size:0.72rem!important;letter-spacing:0.1em!important;font-weight:700!important;border-radius:8px!important;transition:all 0.2s!important;border:none!important;}
.stButton>button:hover{transform:translateY(-1px)!important;box-shadow:var(--glow-cyan)!important;}
.sess-card{background:var(--bg-card);border:1px solid var(--border);border-radius:8px;padding:0.5rem 0.7rem;margin-bottom:0.35rem;}
.sess-card.active{border-color:var(--accent-cyan);}
.sess-title{font-family:'Space Mono',monospace;font-size:0.66rem;color:var(--text-primary);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.sess-meta{font-family:'Space Mono',monospace;font-size:0.57rem;color:var(--text-muted);margin-top:0.15rem;}
.top-bar{display:flex;align-items:center;justify-content:space-between;padding:0.5rem 0 1rem;border-bottom:1px solid var(--border);margin-bottom:1rem;}
.top-title{font-family:'Syne',sans-serif;font-weight:700;font-size:1.05rem;}
.stats-row{display:flex;gap:0.5rem;margin-bottom:0.8rem;flex-wrap:wrap;}
.stat-chip{background:var(--bg-card);border:1px solid var(--border);border-radius:6px;padding:0.25rem 0.6rem;font-family:'Space Mono',monospace;font-size:0.6rem;color:var(--text-muted);}
.stat-chip span{color:var(--accent-cyan);font-weight:700;}
.welcome-screen{text-align:center;padding:2.5rem 2rem;}
.welcome-icon{font-size:3rem;margin-bottom:0.8rem;display:block;animation:float 3s ease-in-out infinite;}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-8px)}}
.welcome-title{font-family:'Syne',sans-serif;font-size:1.5rem;font-weight:700;margin-bottom:0.4rem;}
.welcome-sub{font-family:'Space Mono',monospace;font-size:0.68rem;color:var(--text-muted);letter-spacing:0.15em;margin-bottom:1.8rem;}
.capability-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:0.7rem;max-width:500px;margin:0 auto;}
.cap-card{background:var(--bg-card);border:1px solid var(--border);border-radius:10px;padding:0.9rem;text-align:left;transition:transform 0.2s;}
.cap-card:hover{transform:translateY(-2px);}
.cap-card.med{border-top:2px solid var(--accent-red);}
.cap-card.code{border-top:2px solid var(--accent-cyan);}
.cap-card.sum{border-top:2px solid var(--accent-amber);}
.cap-card.gen{border-top:2px solid var(--accent-purple);}
.cap-icon{font-size:1.2rem;margin-bottom:0.35rem;display:block;}
.cap-title{font-family:'Syne',sans-serif;font-weight:700;font-size:0.82rem;margin-bottom:0.2rem;}
.cap-desc{font-size:0.7rem;color:var(--text-muted);line-height:1.5;}
.disclaimer{background:rgba(255,184,0,0.06);border:1px solid rgba(255,184,0,0.2);border-radius:8px;padding:0.45rem 0.7rem;font-family:'Space Mono',monospace;font-size:0.6rem;color:var(--accent-amber);margin-top:0.6rem;}
[data-testid="stSelectbox"]>div>div{background:var(--bg-card)!important;border:1px solid var(--border)!important;border-radius:8px!important;color:var(--text-primary)!important;font-family:'Space Mono',monospace!important;font-size:0.75rem!important;}
.typing-dots{display:flex;gap:4px;padding:0.5rem 0;}
.typing-dots span{width:7px;height:7px;background:var(--accent-cyan);border-radius:50%;animation:dot-bounce 1.2s ease-in-out infinite;}
.typing-dots span:nth-child(2){animation-delay:0.2s}
.typing-dots span:nth-child(3){animation-delay:0.4s}
@keyframes dot-bounce{0%,80%,100%{transform:scale(0.7);opacity:0.4}40%{transform:scale(1);opacity:1}}

/* ── File uploader ── */
[data-testid="stFileUploader"]{background:var(--bg-card)!important;border:1px dashed var(--border)!important;border-radius:10px!important;padding:0.5rem!important;}
[data-testid="stFileUploader"]:hover{border-color:var(--accent-cyan)!important;}
[data-testid="stFileUploader"] label{font-family:'Space Mono',monospace!important;font-size:0.68rem!important;color:var(--text-muted)!important;}
[data-testid="stFileUploader"] section{background:transparent!important;border:none!important;}
[data-testid="stFileUploader"] button{background:var(--bg-secondary)!important;border:1px solid var(--border)!important;color:var(--accent-cyan)!important;font-family:'Space Mono',monospace!important;font-size:0.68rem!important;border-radius:6px!important;}

/* ── File badge ── */
.file-badge{display:inline-flex;align-items:center;gap:0.5rem;background:rgba(0,212,255,0.07);border:1px solid rgba(0,212,255,0.2);border-radius:8px;padding:0.4rem 0.8rem;font-family:'Space Mono',monospace;font-size:0.65rem;color:var(--accent-cyan);margin-bottom:0.6rem;}
.file-badge-sum{background:rgba(255,184,0,0.07);border-color:rgba(255,184,0,0.2);color:var(--accent-amber);}

/* ── Mode switch notice ── */
.mode-switch-notice{background:rgba(155,93,229,0.08);border:1px solid rgba(155,93,229,0.25);border-radius:8px;padding:0.5rem 0.8rem;font-family:'Space Mono',monospace;font-size:0.65rem;color:var(--accent-purple);margin-bottom:0.8rem;text-align:center;}
</style>
""", unsafe_allow_html=True)

# ── File reading helpers ─────────────────────────────────────────────────────
def read_uploaded_file(uploaded_file) -> str:
    """Extract text from uploaded file — txt, py, js, md, csv, pdf."""
    name = uploaded_file.name.lower()
    raw = uploaded_file.read()

    if name.endswith(".pdf"):
        try:
            import pdfplumber
            with pdfplumber.open(io.BytesIO(raw)) as pdf:
                return "\n".join(p.extract_text() or "" for p in pdf.pages)
        except ImportError:
            try:
                import PyPDF2
                reader = PyPDF2.PdfReader(io.BytesIO(raw))
                return "\n".join(p.extract_text() or "" for p in reader.pages)
            except ImportError:
                return "[PDF reading requires pdfplumber or PyPDF2. Run: pip install pdfplumber]"
    else:
        for enc in ("utf-8", "latin-1", "cp1252"):
            try:
                return raw.decode(enc)
            except Exception:
                continue
        return "[Could not decode file]"

# ── Persistent history helpers ───────────────────────────────────────────────
HISTORY_FILE = "nexus_chat_history.json"

def load_all_sessions():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return {}
    return {}

def save_session(session_id, messages, mode_key):
    data = load_all_sessions()
    first_user = next((m["content"][:45] for m in messages if m["role"] == "user"), "New Chat")
    data[session_id] = {
        "id": session_id,
        "title": first_user,
        "mode": mode_key,
        "messages": messages,
        "updated": datetime.now().strftime("%d %b %Y · %H:%M"),
    }
    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

def delete_session(session_id):
    data = load_all_sessions()
    data.pop(session_id, None)
    with open(HISTORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

def new_session_id():
    return datetime.now().strftime("session_%Y%m%d_%H%M%S_%f")

# ── Session state ────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "api_configured" not in st.session_state:
    st.session_state.api_configured = False
if "current_session_id" not in st.session_state:
    st.session_state.current_session_id = new_session_id()
if "active_mode" not in st.session_state:
    st.session_state.active_mode = None          # track mode for change detection
if "uploaded_file_content" not in st.session_state:
    st.session_state.uploaded_file_content = None
if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None

# ── Mode configs ─────────────────────────────────────────────────────────────
MODES = {
    "⚕️  Medical Assistant": {
        "key": "medical", "icon": "⚕️",
        "system_prompt": "You are NEXUS Medical AI — an expert medical assistant with deep knowledge in medicine, symptoms, diagnostics, treatments and pharmacology. Provide accurate, evidence-based medical information. Always recommend consulting a licensed healthcare provider for personal medical decisions. For emergencies, direct to emergency services. Use clear language.",
        "placeholder": "Describe symptoms, ask about medications, conditions, or health topics...",
        "has_upload": False,
    },
    "💻  Coding Assistant": {
        "key": "coding", "icon": "💻",
        "system_prompt": "You are NEXUS Code AI — an elite software engineer proficient in all programming languages, frameworks, algorithms, and best practices. Write clean, efficient, well-commented code. Explain what code does and why. Provide complete runnable examples. Debug issues methodically. Use markdown code blocks with language tags for all code.",
        "placeholder": "Ask about the uploaded file, or type your coding question...",
        "has_upload": True,
        "upload_label": "📎 Upload code file (.py .js .ts .java .cpp .go .rs .txt ...)",
        "upload_types": ["py","js","ts","jsx","tsx","java","cpp","c","cs","go","rs","rb","php","swift","kt","txt","md","html","css","json","yaml","yml","sh","sql"],
        "upload_color": "coding",
    },
    "📄  Summarizer": {
        "key": "summarize", "icon": "📄",
        "system_prompt": "You are NEXUS Summary AI — a world-class content analyst and summarizer. Extract key points and critical insights. Structure summaries clearly. Provide TL;DR, bullet points, and detailed versions as appropriate. Highlight important data, statistics, dates, and names.",
        "placeholder": "Ask me to summarize the uploaded file, or paste text directly...",
        "has_upload": True,
        "upload_label": "📎 Upload document (.txt .md .pdf .csv ...)",
        "upload_types": ["txt","md","pdf","csv","json","html","log","rst"],
        "upload_color": "summarize",
    },
    "🌐  General AI": {
        "key": "general", "icon": "🌐",
        "system_prompt": "You are NEXUS AI — a highly capable, versatile AI assistant. You excel at analysis, creative writing, research, problem-solving, mathematics, science, history, and philosophy. Provide thoughtful, accurate, nuanced responses. Think step-by-step for complex problems.",
        "placeholder": "Ask me anything — analysis, writing, research, math, philosophy...",
        "has_upload": False,
    },
}

MODE_ICONS = {"medical": "⚕️", "coding": "💻", "summarize": "📄", "general": "🌐"}

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="nexus-header">
      <span class="nexus-logo">NEXUS</span>
      <span class="nexus-sub">AI · Intelligence Platform</span>
      <div class="nexus-divider"></div>
    </div>""", unsafe_allow_html=True)

    st.markdown('<div class="mode-label">⬡ Groq API Key</div>', unsafe_allow_html=True)
    api_key = st.text_input("API Key", type="password", placeholder="gsk_...", label_visibility="collapsed")

    if api_key:
        if api_key.startswith("gsk_"):
            st.session_state.api_configured = True
            st.markdown('<div class="status-badge status-online"><span class="status-dot"></span>SYSTEM ONLINE</div>', unsafe_allow_html=True)
        else:
            st.session_state.api_configured = False
            st.markdown('<div class="status-badge status-offline"><span class="status-dot"></span>INVALID KEY FORMAT</div>', unsafe_allow_html=True)
    else:
        st.session_state.api_configured = False
        st.markdown('<div class="status-badge status-offline"><span class="status-dot"></span>NO API KEY</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="mode-label">⬡ Select Mode</div>', unsafe_allow_html=True)
    selected_mode = st.radio("Mode", list(MODES.keys()), label_visibility="collapsed")
    mode = MODES[selected_mode]

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="mode-label">⬡ Model</div>', unsafe_allow_html=True)
    model_choice = st.selectbox("Model",
        ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768", "gemma2-9b-it"],
        label_visibility="collapsed")

    st.markdown("<br>", unsafe_allow_html=True)
    all_sessions = load_all_sessions()
    msg_count = len(st.session_state.messages)
    user_count = sum(1 for m in st.session_state.messages if m["role"] == "user")
    st.markdown(f"""
    <div class="stats-row">
      <div class="stat-chip">Messages: <span>{msg_count}</span></div>
      <div class="stat-chip">Queries: <span>{user_count}</span></div>
      <div class="stat-chip">Saved: <span>{len(all_sessions)}</span></div>
    </div>""", unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        if st.button("＋ New Chat", use_container_width=True):
            if st.session_state.messages:
                save_session(st.session_state.current_session_id, st.session_state.messages, mode["key"])
            st.session_state.messages = []
            st.session_state.current_session_id = new_session_id()
            st.session_state.uploaded_file_content = None
            st.session_state.uploaded_file_name = None
            st.rerun()
    with c2:
        if st.button("⟳ Clear", use_container_width=True):
            delete_session(st.session_state.current_session_id)
            st.session_state.messages = []
            st.session_state.current_session_id = new_session_id()
            st.session_state.uploaded_file_content = None
            st.session_state.uploaded_file_name = None
            st.rerun()

    # ── History panel ────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="mode-label">⬡ Chat History</div>', unsafe_allow_html=True)

    all_sessions = load_all_sessions()
    sorted_sessions = sorted(all_sessions.values(), key=lambda x: x.get("updated", ""), reverse=True)

    if not sorted_sessions:
        st.markdown('<div style="font-family:Space Mono,monospace;font-size:0.63rem;color:#5a7a8a;padding:0.4rem 0.2rem">No saved sessions yet</div>', unsafe_allow_html=True)
    else:
        for sess in sorted_sessions[:20]:
            sid = sess["id"]
            icon = MODE_ICONS.get(sess.get("mode", "general"), "🌐")
            title = sess.get("title", "Chat")[:34]
            updated = sess.get("updated", "")
            is_active = (sid == st.session_state.current_session_id)
            card_cls = "sess-card active" if is_active else "sess-card"
            n_msgs = len(sess.get("messages", []))
            st.markdown(f"""
            <div class="{card_cls}">
              <div class="sess-title">{icon} {title}</div>
              <div class="sess-meta">{updated} · {n_msgs} msgs</div>
            </div>""", unsafe_allow_html=True)
            b1, b2 = st.columns([3, 1])
            with b1:
                if st.button("Load", key=f"load_{sid}", use_container_width=True):
                    if st.session_state.messages:
                        save_session(st.session_state.current_session_id, st.session_state.messages, mode["key"])
                    st.session_state.messages = sess["messages"]
                    st.session_state.current_session_id = sid
                    st.session_state.uploaded_file_content = None
                    st.session_state.uploaded_file_name = None
                    st.rerun()
            with b2:
                if st.button("🗑", key=f"del_{sid}", use_container_width=True):
                    delete_session(sid)
                    if sid == st.session_state.current_session_id:
                        st.session_state.messages = []
                        st.session_state.current_session_id = new_session_id()
                    st.rerun()

    if mode["key"] == "medical":
        st.markdown('<div class="disclaimer">⚠ NOT A SUBSTITUTE FOR PROFESSIONAL MEDICAL ADVICE. CONSULT A LICENSED PHYSICIAN.</div>', unsafe_allow_html=True)

# ── Mode-change detection → clear chat ───────────────────────────────────────
if st.session_state.active_mode is None:
    st.session_state.active_mode = mode["key"]

mode_switched = (st.session_state.active_mode != mode["key"])
if mode_switched:
    # Save current chat before switching
    if st.session_state.messages:
        save_session(st.session_state.current_session_id, st.session_state.messages, st.session_state.active_mode)
    st.session_state.messages = []
    st.session_state.current_session_id = new_session_id()
    st.session_state.uploaded_file_content = None
    st.session_state.uploaded_file_name = None
    st.session_state.active_mode = mode["key"]
    st.rerun()

# ── Main area ─────────────────────────────────────────────────────────────────
mode_class = {"medical":"mode-medical","coding":"mode-coding","summarize":"mode-summarize","general":"mode-general"}
mode_label_map = {"medical":"⚕️ MEDICAL","coding":"💻 CODING","summarize":"📄 SUMMARIZER","general":"🌐 GENERAL AI"}

st.markdown(f"""
<div class="top-bar">
  <div class="top-title">NEXUS <span style="color:var(--text-muted);font-weight:400">Intelligence</span></div>
  <div class="mode-indicator {mode_class[mode['key']]}" style="margin:0">{mode_label_map[mode['key']]}</div>
</div>""", unsafe_allow_html=True)

# ── File uploader (Coding & Summarizer only) ──────────────────────────────────
if mode["has_upload"]:
    up_col, info_col = st.columns([3, 2])
    with up_col:
        uploaded = st.file_uploader(
            mode["upload_label"],
            type=mode["upload_types"],
            key=f"uploader_{mode['key']}",
            label_visibility="visible"
        )
        if uploaded is not None:
            content = read_uploaded_file(uploaded)
            st.session_state.uploaded_file_content = content
            st.session_state.uploaded_file_name = uploaded.name

    with info_col:
        if st.session_state.uploaded_file_name:
            color_cls = "file-badge-sum" if mode["key"] == "summarize" else ""
            preview_len = len(st.session_state.uploaded_file_content or "")
            st.markdown(f"""
            <div class="file-badge {color_cls}">
              📄 <strong>{st.session_state.uploaded_file_name}</strong>
              &nbsp;·&nbsp; {preview_len:,} chars loaded
            </div>""", unsafe_allow_html=True)
            if st.button("✕ Remove file", key="remove_file"):
                st.session_state.uploaded_file_content = None
                st.session_state.uploaded_file_name = None
                st.rerun()
        else:
            st.markdown("""
            <div style="font-family:'Space Mono',monospace;font-size:0.63rem;color:#5a7a8a;padding:0.6rem 0">
              Upload a file and ask questions about it, or type directly below.
            </div>""", unsafe_allow_html=True)

# ── Chat messages ─────────────────────────────────────────────────────────────
def format_content(text):
    text = re.sub(r'```(\w*)\n(.*?)```', lambda m: f'<pre><code>{m.group(2)}</code></pre>', text, flags=re.DOTALL)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'\*(.+?)\*', r'<em>\1</em>', text)
    text = text.replace('\n', '<br>')
    return text

chat_html = '<div class="chat-container" id="chat-area">'

if not st.session_state.messages:
    chat_html += f"""
    <div class="welcome-screen">
      <span class="welcome-icon">{mode['icon']}</span>
      <div class="welcome-title">Ready to assist</div>
      <div class="welcome-sub">NEXUS · {mode['key'].upper()} INTELLIGENCE</div>
      <div class="capability-grid">
        <div class="cap-card med"><span class="cap-icon">⚕️</span><div class="cap-title">Medical</div><div class="cap-desc">Symptoms, diagnoses, medications & health guidance</div></div>
        <div class="cap-card code"><span class="cap-icon">💻</span><div class="cap-title">Coding</div><div class="cap-desc">Debug, build, review & optimize code in any language</div></div>
        <div class="cap-card sum"><span class="cap-icon">📄</span><div class="cap-title">Summarize</div><div class="cap-desc">Condense articles, papers & documents instantly</div></div>
        <div class="cap-card gen"><span class="cap-icon">🌐</span><div class="cap-title">General AI</div><div class="cap-desc">Research, analysis, writing & problem solving</div></div>
      </div>
    </div>"""
else:
    for msg in st.session_state.messages:
        role = msg["role"]
        content = format_content(msg["content"])
        ts = msg.get("timestamp", "")
        mk = msg.get("mode", mode["key"])
        if role == "user":
            chat_html += f'<div class="msg-row user"><div class="msg-avatar avatar-user">U</div><div><div class="msg-bubble bubble-user">{content}</div><div class="msg-meta" style="text-align:right">{ts}</div></div></div>'
        else:
            chat_html += f'<div class="msg-row assistant"><div class="msg-avatar avatar-ai">N</div><div><div class="msg-bubble bubble-ai {mk}">{content}</div><div class="msg-meta">{ts}</div></div></div>'

chat_html += '</div>'
st.markdown(chat_html, unsafe_allow_html=True)
st.markdown('<script>const c=document.getElementById("chat-area");if(c)c.scrollTop=c.scrollHeight;</script>', unsafe_allow_html=True)

# ── Input row ─────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col1, col2 = st.columns([11, 1])
with col1:
    user_input = st.text_area("Message", placeholder=mode["placeholder"], height=80, key="chat_input", label_visibility="collapsed")
with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    send = st.button("➤", use_container_width=True)

# Quick prompts
quick_prompts = {
    "medical":   ["Symptoms of diabetes?", "Drug interaction check", "First aid for burns"],
    "coding":    ["Explain this code", "Find bugs in the file", "Optimize this code"],
    "summarize": ["Summarize the file", "Key bullet points", "Executive summary"],
    "general":   ["Explain quantum computing", "Write a business email", "Solve a math problem"],
}
qp_cols = st.columns(3)
for i, qp in enumerate(quick_prompts[mode["key"]]):
    with qp_cols[i]:
        if st.button(qp, key=f"qp_{i}", use_container_width=True):
            user_input = qp
            send = True

# ── Send & respond ────────────────────────────────────────────────────────────
if send and user_input and user_input.strip():
    if not st.session_state.api_configured:
        st.error("⚠ Please enter a valid Groq API key in the sidebar.")
    else:
        ts = datetime.now().strftime("%d %b · %H:%M")

        # If file is uploaded, prepend its content to the user message for the API
        # but show only the user's question in the chat bubble
        display_content = user_input.strip()
        api_content = user_input.strip()

        if mode["has_upload"] and st.session_state.uploaded_file_content:
            fname = st.session_state.uploaded_file_name or "uploaded file"
            file_ctx = (
                f"I have uploaded a file named '{fname}'. Here is its full content:\n\n"
                f"```\n{st.session_state.uploaded_file_content[:12000]}\n```\n\n"
                f"Based on the above file content, please answer: {user_input.strip()}"
            )
            api_content = file_ctx

        st.session_state.messages.append({
            "role": "user",
            "content": display_content,
            "timestamp": ts,
            "mode": mode["key"]
        })

        try:
            client = Groq(api_key=api_key)

            # Build message history
            messages_payload = [{"role": "system", "content": mode["system_prompt"]}]
            for m in st.session_state.messages[:-1]:
                messages_payload.append({
                    "role": "user" if m["role"] == "user" else "assistant",
                    "content": m["content"]
                })
            # Last message uses file-enriched content
            messages_payload.append({"role": "user", "content": api_content})

            with st.spinner(""):
                st.markdown(
                    '<div style="display:flex;align-items:center;gap:0.6rem;padding:0.3rem 0 0.5rem">'
                    '<div class="typing-dots"><span></span><span></span><span></span></div>'
                    '<span style="font-family:Space Mono,monospace;font-size:0.68rem;color:#5a7a8a">NEXUS is thinking…</span>'
                    '</div>',
                    unsafe_allow_html=True
                )
                response = client.chat.completions.create(
                    model=model_choice,
                    messages=messages_payload,
                    max_tokens=4096,
                )
                ai_text = response.choices[0].message.content

            ts2 = datetime.now().strftime("%d %b · %H:%M")
            st.session_state.messages.append({
                "role": "assistant",
                "content": ai_text,
                "timestamp": ts2,
                "mode": mode["key"]
            })

            save_session(st.session_state.current_session_id, st.session_state.messages, mode["key"])
            st.rerun()

        except Exception as e:
            err = str(e)
            if "401" in err or "authentication" in err.lower() or "api_key" in err.lower():
                st.error("⚠ Invalid Groq API key. Get yours at console.groq.com")
            elif "429" in err or "quota" in err.lower() or "rate" in err.lower():
                st.error("⚠ Rate limit exceeded. Please check your Groq account at console.groq.com")
            elif "404" in err or "not found" in err.lower():
                st.error("⚠ Model not found. Try selecting a different model in the sidebar.")
            else:
                st.error(f"⚠ Error: {err}")
