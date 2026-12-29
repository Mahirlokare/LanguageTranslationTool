import streamlit as st
from chatbot.engine import FAQEngine

st.set_page_config(page_title="Askwise | FAQ Assistant", page_icon="✦", layout="wide", initial_sidebar_state="collapsed")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--ink:#17231f;--muted:#75817a;--line:#e5ebe6;--accent:#176b50;--soft:#edf6f0;--paper:#fbfcfa}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--paper)}
.block-container{max-width:1120px;padding-top:2rem;padding-bottom:4rem}
.hero{padding:30px 34px;border:1px solid var(--line);border-radius:24px;background:linear-gradient(120deg,#f0f7f1,#fff 65%);margin-bottom:24px}
.eyebrow{font-size:12px;font-weight:700;letter-spacing:2px;text-transform:uppercase;color:var(--accent)}
.hero h1{font-family:Manrope,sans-serif;font-size:clamp(34px,5vw,52px);line-height:1.05;letter-spacing:-2px;margin:12px 0}
.hero p{color:#68766d;font-size:16px;max-width:650px}
.metric{border:1px solid var(--line);border-radius:16px;padding:16px 18px;background:#fff}
.metric strong{font-family:Manrope;font-size:24px;display:block}
.metric span{font-size:12px;color:var(--muted)}
.chat-card{border:1px solid var(--line);border-radius:18px;background:white;padding:18px 20px;margin:12px 0}
.user-card{background:#eff5f0;border-color:#dce9df}
.answer-label{font-size:11px;font-weight:700;letter-spacing:1.2px;color:var(--accent);text-transform:uppercase;margin-bottom:8px}
div[data-testid="stChatInput"]{border-radius:16px}
.stButton>button{border-radius:12px;border:1px solid var(--line);font-weight:600}
footer{visibility:hidden}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_engine():
    return FAQEngine.from_json("data/faqs.json")

engine=load_engine()
if "messages" not in st.session_state: st.session_state.messages=[]
if "asked" not in st.session_state: st.session_state.asked=0

st.markdown("""<section class="hero"><div class="eyebrow">✦ Knowledge, made conversational</div><h1>Answers without<br>the search spiral.</h1><p>Ask a question about AI, machine learning, Python, data science or software engineering. Askwise finds the closest verified FAQ using semantic text matching.</p></section>""",unsafe_allow_html=True)

m1,m2,m3=st.columns(3)
with m1: st.markdown(f'<div class="metric"><strong>{len(engine.faqs)}</strong><span>Curated FAQ entries</span></div>',unsafe_allow_html=True)
with m2: st.markdown('<div class="metric"><strong>TF–IDF</strong><span>Text feature extraction</span></div>',unsafe_allow_html=True)
with m3: st.markdown('<div class="metric"><strong>Cosine</strong><span>Similarity ranking</span></div>',unsafe_allow_html=True)

left,right=st.columns([1.75,1],gap="large")
with left:
    st.subheader("Ask Askwise")
    st.caption("Try a suggested question or type your own.")
    suggestions=["What is the difference between AI and ML?","How does a neural network learn?","What is overfitting?","When should I use a SQL database?"]
    cols=st.columns(2)
    for i,q in enumerate(suggestions):
        if cols[i%2].button(q,key=f"suggest{i}",use_container_width=True):
            st.session_state.pending_question=q
    for msg in st.session_state.messages:
        cls="chat-card user-card" if msg["role"]=="user" else "chat-card"
        label="YOU" if msg["role"]=="user" else "ASKWISE"
        st.markdown(f'<div class="{cls}"><div class="answer-label">{label}</div>{msg["content"]}</div>',unsafe_allow_html=True)
        if msg.get("meta"):
            st.caption(msg["meta"])
    question=st.chat_input("Ask a question about technology…")
    if "pending_question" in st.session_state:
        question=st.session_state.pop("pending_question")
    if question:
        st.session_state.messages.append({"role":"user","content":question})
        match=engine.answer(question)
        if match:
            response=match["answer"]
            meta=f"Matched FAQ: {match['question']} · Similarity: {match['score']:.0%} · {match['category']}"
        else:
            response="I couldn't find a sufficiently close match in this FAQ collection. Try rephrasing your question or choose one of the suggested topics. I can currently answer questions about AI, ML, Python, data science and software engineering."
            meta="No confident FAQ match — fallback response"
        st.session_state.messages.append({"role":"assistant","content":response,"meta":meta})
        st.session_state.asked+=1
        st.rerun()
with right:
    st.subheader("Explore topics")
    st.caption("Browse the knowledge base by category.")
    categories=sorted({f["category"] for f in engine.faqs})
    selected=st.selectbox("Category",["All topics"]+categories,label_visibility="collapsed")
    visible=engine.faqs if selected=="All topics" else [f for f in engine.faqs if f["category"]==selected]
    st.markdown(f"**{len(visible)} questions**")
    for item in visible:
        with st.expander(item["question"]):
            st.write(item["answer"])
    st.divider()
    if st.button("Clear conversation",use_container_width=True):
        st.session_state.messages=[]
        st.session_state.asked=0
        st.rerun()
    st.caption("Askwise uses a local FAQ knowledge base. It does not send your questions to an external AI service.")

st.markdown("<div style='text-align:center;color:#87928a;font-size:12px;margin-top:34px'>ASKWISE · CODEALPHA TASK 2 · FAQ CHATBOT</div>",unsafe_allow_html=True)
