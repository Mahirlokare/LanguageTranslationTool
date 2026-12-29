"""Lingua — a focused, accessible translation workspace."""
import html
import streamlit as st
from translator.languages import LANGUAGES
from translator.service import TranslationError, translate_text

st.set_page_config(page_title="Lingua — Translation workspace", page_icon="L", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--ink:#202a35;--muted:#66727e;--line:#dfe5e8;--paper:#fff;--canvas:#f5f7f6;--brand:#176b5b;--brand-dark:#105244;--soft:#eaf3f0}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)} .stApp{background:var(--canvas)} .block-container{max-width:1120px;padding:2.2rem 1.5rem 3rem}
header[data-testid="stHeader"]{background:transparent}.brandline{display:flex;align-items:center;gap:.65rem;color:var(--brand);font-weight:700;letter-spacing:.02em}
.brandmark{display:inline-flex;align-items:center;justify-content:center;width:2rem;height:2rem;border-radius:8px;background:var(--brand);color:white;font-family:Manrope,sans-serif;font-weight:800}
.hero{padding:1.5rem 0 1.25rem}.eyebrow{color:var(--brand);text-transform:uppercase;font-size:.72rem;font-weight:700;letter-spacing:.12em}
.hero h1{font-family:Manrope,sans-serif;font-size:clamp(2.1rem,4vw,3.15rem);letter-spacing:-.055em;line-height:1.12;margin:.55rem 0 .65rem;color:#1d2a30}
.hero p{color:var(--muted);font-size:1rem;max-width:650px;line-height:1.65;margin:0}
div[data-testid="stVerticalBlockBorderWrapper"]{background:var(--paper);border:1px solid var(--line);border-radius:14px}
.panel-heading{display:flex;align-items:center;gap:.55rem;font-family:Manrope,sans-serif;font-weight:700;font-size:1.02rem;color:#26343b;margin-bottom:.35rem}
.step{display:inline-flex;align-items:center;justify-content:center;width:1.55rem;height:1.55rem;border-radius:6px;background:var(--soft);color:var(--brand);font-size:.76rem;font-weight:700}
.stTextArea textarea{border:1px solid var(--line);border-radius:9px;background:#fff;color:var(--ink);font-size:.97rem;line-height:1.6;padding:.85rem}
.stTextArea textarea:focus{border-color:var(--brand);box-shadow:0 0 0 1px var(--brand)}div[data-baseweb="select"]>div{border-radius:9px;border-color:var(--line);min-height:2.7rem}
div.stButton>button,div.stDownloadButton>button{min-height:2.7rem;border-radius:9px;font-weight:600}
div.stButton>button[kind="primary"]{background:var(--brand);border-color:var(--brand)}div.stButton>button[kind="primary"]:hover{background:var(--brand-dark);border-color:var(--brand-dark)}
.helper{color:var(--muted);font-size:.8rem}.result-empty{min-height:220px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1px dashed #cbd5d7;border-radius:10px;background:#fbfcfc;color:#718087;padding:1.2rem}
.result-empty strong{color:#43525a;font-weight:600;margin-bottom:.35rem}.result-copy{border:1px solid var(--line);border-radius:9px;background:#fbfcfc;padding:1rem;min-height:220px;white-space:pre-wrap;line-height:1.65;overflow-wrap:anywhere}
@media(max-width:700px){.block-container{padding:1.2rem .85rem 2rem}.hero{padding-top:1rem}.hero h1{font-size:2.25rem}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{scroll-behavior:auto!important;transition:none!important;animation:none!important}}footer{visibility:hidden}
</style>
""", unsafe_allow_html=True)

for key, default in (("translation_result", ""), ("last_source_name", ""), ("last_target_name", "")):
    if key not in st.session_state: st.session_state[key] = default

st.markdown('<div class="brandline"><span class="brandmark">L</span><span>LINGUA</span><span class="helper">/ Translation workspace</span></div>', unsafe_allow_html=True)
st.markdown("""
<section class="hero">
<div class="eyebrow">A clearer way to communicate</div>
<h1>Keep the meaning.<br>Change the language.</h1>
<p>Translate everyday text in a calm, focused workspace. Choose your languages, review the result, then download it for your next conversation or document.</p>
</section>
""", unsafe_allow_html=True)

left, right = st.columns(2, gap="large")
with left:
    with st.container(border=True):
        st.markdown('<div class="panel-heading"><span class="step">01</span> Your text</div>', unsafe_allow_html=True)
        source_options = list(LANGUAGES)
        source_name = st.selectbox("Translate from", source_options, index=source_options.index("English"), key="source_language")
        source_text = st.text_area("Text to translate", height=220, max_chars=5000, placeholder="Write or paste your text here…", key="source_text", help="Up to 5,000 characters per translation.")
        st.caption(f"{len(source_text):,} / 5,000 characters")
with right:
    with st.container(border=True):
        st.markdown('<div class="panel-heading"><span class="step">02</span> Translation</div>', unsafe_allow_html=True)
        target_options = [name for name in LANGUAGES if name != "Auto-detect"]
        target_name = st.selectbox("Translate to", target_options, index=target_options.index("Hindi"), key="target_language")
        result = st.session_state.translation_result
        if result:
            st.markdown(f'<div class="result-copy">{html.escape(result)}</div>', unsafe_allow_html=True)
            st.caption(f"{st.session_state.last_source_name} → {st.session_state.last_target_name}")
        else:
            st.markdown('<div class="result-empty"><strong>Your translation will appear here</strong><span>Choose a target language and select Translate.</span></div>', unsafe_allow_html=True)
            st.caption("Translation output")

st.write("")
def clear_workspace() -> None:
    """Reset result and input before Streamlit instantiates the widgets again."""
    st.session_state.translation_result = ""
    st.session_state.last_source_name = ""
    st.session_state.last_target_name = ""
    st.session_state.source_text = ""


translate_col, clear_col, _ = st.columns([1.35, 1, 2.2])
with translate_col: translate_clicked = st.button("Translate text", type="primary", use_container_width=True)
with clear_col: st.button("Clear workspace", use_container_width=True, on_click=clear_workspace)
if translate_clicked:
    if not source_text.strip(): st.warning("Add some text first, then try translating again.")
    else:
        source_code, target_code = LANGUAGES[source_name], LANGUAGES[target_name]
        if source_code == target_code: st.warning("Choose two different languages to translate between.")
        else:
            try:
                with st.spinner("Translating your text…"):
                    translated = translate_text(source_text, source_code, target_code)
                st.session_state.translation_result = translated
                st.session_state.last_source_name = source_name
                st.session_state.last_target_name = target_name
                st.rerun()
            except TranslationError as exc: st.error(str(exc))
if st.session_state.translation_result:
    st.divider()
    st.markdown("**Use your translation**")
    st.download_button("Download as text file", data=st.session_state.translation_result.encode("utf-8"), file_name="lingua-translation.txt", mime="text/plain")
    st.caption("Review important or formal translations before sharing. Machine translation can miss context and nuance.")
st.divider()
with st.expander("About Lingua and translation quality"):
    st.write("Lingua is a lightweight language translation tool built for CodeAlpha AI Internship Task 1. It uses the MyMemory Translation API and requires an internet connection. Avoid entering passwords, personal records, or other confidential information. Translation quality depends on language coverage and the external provider; review high-stakes text with a fluent speaker.")
st.markdown('<p class="helper">Python · Streamlit · MyMemory Translation API</p>', unsafe_allow_html=True)
