import base64, html, io, os
from datetime import datetime
from zoneinfo import ZoneInfo
import plotly.graph_objects as go
import streamlit as st
from PIL import Image

PAGES = {  # page: (icon, English, Tamil)
    "Dashboard": ("🏠", "Dashboard", "முகப்பு"),
    "AI Disease Prediction": ("💜", "Healthcare", "மருத்துவம்"),
    "AI Skin Disease Detection": ("🩵", "Skin Detection", "தோல் பரிசோதனை"),
    "Smart Crop Disease Detection": ("🌿", "Crop Disease", "பயிர் நோய்"),
    "AI Smart Irrigation": ("💧", "Smart Irrigation", "நீர்ப்பாசனம்"),
    "AI Crop Yield Prediction": ("🌾", "Crop Yield", "மகசூல்"),
    "History & Reports": ("📋", "History & Reports", "வரலாறு"),
    "Settings": ("⚙️", "Settings", "அமைப்புகள்"),
    "About": ("ℹ️", "About", "பற்றி"),
}

CSS = """<style>
.stApp{background:#061129;color:#eef2ff}
header[data-testid="stHeader"]{background:transparent}
.block-container{max-width:100%;padding:2.5rem 1.2rem 1rem}
section[data-testid="stSidebar"]{background:linear-gradient(#08142f,#061129);border-right:1px solid #1c3160}
section[data-testid="stSidebar"] *{color:#e5edff}
.st-key-page label{width:100%;padding:9px 12px;border-radius:10px}
.st-key-page label>div:first-child{display:none}
.st-key-page label:has(input:checked){background:linear-gradient(90deg,#0a5cff,#0a3aa8)}
.panel,.bar{background:#0a1a3d;border:1px solid #1d3a75;border-radius:12px;padding:14px;margin-bottom:12px}
.bar,.row{display:flex;gap:12px;align-items:center;justify-content:space-between}
.hero{border:1px solid #22d3ee;border-radius:14px;padding:30px 40px;margin-bottom:14px;background-size:cover;background-position:center}
.hero h1{margin:0;color:#fff;font-size:44px}.hero b{color:#22d3ee}
.card{height:220px;border-radius:12px;border:1px solid;display:flex;flex-direction:column;justify-content:flex-end;text-align:center;padding:10px;background-size:cover;background-position:center}
.card b{font-size:16px}.card small{color:#dbe4ff}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.stat{border-radius:9px;padding:8px 10px;font-size:11px}.stat b{display:block;font-size:20px}
</style>"""

CARDS = [  # page, title, Tamil, subtitle, image, colour
    ("AI Disease Prediction", "AI Disease Prediction System", "AI நோய் கணிப்பு", "Diabetes, Heart, Kidney, Liver & More", "disease", "#ff2d55"),
    ("AI Skin Disease Detection", "AI Skin Disease Detection", "AI தோல் நோய் கண்டறிதல்", "7 types of skin lesions", "skin", "#8b3dff"),
    ("Smart Crop Disease Detection", "Smart Crop Disease Detection", "பயிர் நோய் கண்டறிதல்", "Identify Plant Diseases", "crop", "#22c02a"),
    ("AI Smart Irrigation", "AI Smart Irrigation System", "ஸ்மார்ட் நீர்ப்பாசனம்", "Predict Water Needs", "irrigation", "#ff8a00"),
    ("AI Crop Yield Prediction", "AI Crop Yield Prediction", "பயிர் மகசூல் கணிப்பு", "Estimate Crop Production", "yield", "#0a84ff"),
]

@st.cache_data
def bg(name):
    for path in (f"assets/{name}_bg.png", f"assets/assets{name}_bg.png.png"):
        if os.path.exists(path):
            img = Image.open(path).convert("RGB")
            img.thumbnail((900, 900))
            buf = io.BytesIO()
            img.save(buf, "JPEG", quality=80)
            return "url(data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode() + ")"
    return "none"

def go_to(page):
    st.session_state.page = page

def sidebar():
    st.markdown(CSS, unsafe_allow_html=True)
    with st.sidebar:
        st.markdown("<div style='text-align:center;font-size:40px'>🌿➕<div style='font-size:22px;font-weight:700'>AI SmartCare</div><div style='font-size:12px'>Smart Health & Agriculture</div></div>", unsafe_allow_html=True)
        ta = st.session_state.get("lang") == "தமிழ்"
        page = st.radio("Navigation", list(PAGES), key="page", label_visibility="collapsed",
                        format_func=lambda p: f"{PAGES[p][0]}  {PAGES[p][2 if ta else 1]}")
        lang = st.radio("Language", ["English", "தமிழ்"], key="lang", horizontal=True, label_visibility="collapsed")
        st.markdown("<p style='text-align:center;font-style:italic'>Smart Decisions...<br>A Healthier Life...<br>A Greener Tomorrow...</p>", unsafe_allow_html=True)
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    st.markdown(f"<div class='bar'><div>👋 <b>Welcome back, Mr. Obito!</b><br><small>Explore AI-powered solutions for better health and smart farming.</small></div><div>📅 {now:%b %d, %Y} &nbsp; 🕓 {now:%I:%M %p} &nbsp; 🔔 &nbsp; 👤</div></div>", unsafe_allow_html=True)
    return page, lang

def dashboard(df, ta, skin_info):
    st.markdown(f"<div class='hero' style='background-image:linear-gradient(90deg,#061a3df2 35%,#061a3d22),{bg('yield')}'><h1><b>AI</b> SmartCare</h1><h4>Integrated AI Healthcare & Smart Agriculture Platform</h4><i style='color:#4ade80'>Predict • Understand • Get Solutions</i></div>", unsafe_allow_html=True)

    for i, (col, (page, title, tamil, sub, img, c)) in enumerate(zip(st.columns(5), CARDS)):
        with col, st.container(key=f"card{i}"):
            st.markdown(f"<style>.st-key-card{i} button{{background:{c};border:0;border-radius:20px;color:#fff}}</style><div class='card' style='border-color:{c};background-image:linear-gradient(to top,{c}ee,{c}22),{bg(img)}'><b>{tamil if ta else title}</b><small>{sub}</small></div>", unsafe_allow_html=True)
            st.button("Start Analysis →", key=f"go{i}", on_click=go_to, args=(page,), use_container_width=True)

    left, mid, right = st.columns([1.9, 1.35, 1])
    with left, st.container(border=True):
        st.markdown("**📊 Overall Analytics**")
        n = len(df)
        conf = f"{df['Confidence'].mean():.1f}%" if n else "—"
        stats = [("Total Predictions", n, "#12306b"), ("Avg Confidence", conf, "#0f4a34"),
                 ("Healthcare", int((df.Category == "Healthcare").sum()), "#35226b"),
                 ("Agriculture", int((df.Category == "Agriculture").sum()), "#5a3a12")]
        st.markdown("<div class='stats'>" + "".join(f"<div class='stat' style='background:{c}'>{l}<b>{v}</b></div>" for l, v, c in stats) + "</div>", unsafe_allow_html=True)
        fig = go.Figure()
        for cat, c in (("Healthcare", "#1e9bff"), ("Agriculture", "#22e58a")):
            d = df[df.Category == cat].groupby("Date").size()
            fig.add_scatter(x=d.index, y=d.values, name=cat, mode="lines+markers", line=dict(color=c, shape="spline"))
        fig.update_layout(template="plotly_dark", height=190, margin=dict(l=0, r=0, t=10, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", legend=dict(orientation="h", y=1.2))
        st.plotly_chart(fig, use_container_width=True)

    with mid:
        skin = df[df.Module == "AI Skin Detection"].head(1)
        if len(skin):
            r = skin.iloc[0]
            info = next((v for v in skin_info.values() if v.get("name") == r.Prediction), {})
            body = f"<p>Possible Skin Disease: <b style='color:#f472b6'>{html.escape(str(r.Prediction))}</b> ({r.Confidence}%)</p>" + "".join(f"<p>• <b>{k.title()}:</b> {', '.join(info[k]) if isinstance(info[k], list) else info[k]}</p>" for k in ("causes", "solution", "precaution") if k in info)
        else:
            body = "<p>Run a skin analysis to see insights here.</p>"
        water = df[df.Module == "Smart Irrigation"].head(1)
        tip = str(water.iloc[0].Prediction) if len(water) else "Run Smart Irrigation to get advice."
        st.markdown(f"<div class='panel'><b>💡 Smart Insights</b>{body}</div><div class='panel' style='background:#0d3b2a;border-color:#22c55e'>🍃 <b>Irrigation Recommendation</b><br>💧 {html.escape(tip)}</div>", unsafe_allow_html=True)

    with right:
        rows = "".join(f"<p>{'🩺' if r.Category == 'Healthcare' else '🌱'} <b>{html.escape(str(r.Module))}</b><br><small>{r.Time}</small></p>" for r in df.head(4).itertuples()) or "<p>No activity yet.</p>"
        st.markdown(f"<div class='panel'><b>🕘 Recent Activity</b>{rows}</div>", unsafe_allow_html=True)
        st.button("View All →", on_click=go_to, args=("History & Reports",))

    st.markdown("<div class='bar'><span>🛡️ Secure & Reliable</span><span>🚀 Powered by AI & ML</span><span>🌐 English / தமிழ்</span><i>Building a Smarter, Healthier and Greener World... 🍃</i></div>", unsafe_allow_html=True)
