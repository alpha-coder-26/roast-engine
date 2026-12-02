import streamlit as st
import html
from pathlib import Path
from questions import questions
from analyzer import analyse_answers

st.set_page_config(page_title="THE ROAST ENGINE", page_icon="🔥", layout="wide")

css_path = Path(__file__).parent / "style.css"
if css_path.exists():
    st.markdown(f"<style>{css_path.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

def safe(value):
    return html.escape(str(value))

def reset_app():
    for key in ["page", "student_name", "question_number", "answers", "report"]:
        st.session_state.pop(key, None)
    st.rerun()

if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "student_name" not in st.session_state:
    st.session_state.student_name = ""
if "question_number" not in st.session_state:
    st.session_state.question_number = 0
if "answers" not in st.session_state:
    st.session_state.answers = [None] * len(questions)

st.markdown("""
<div class="main-header">
  <div class="brand">🔥 THE ROAST ENGINE</div>
  <div class="tagline">YOUR COLLEGE LIFE. OUR INVESTIGATION.</div>
</div>
""", unsafe_allow_html=True)

if st.session_state.page == "welcome":
    st.markdown("""
    <div class="hero-panel">
      <div class="hero-icon">🔥 🧠 🔥</div>
      <div class="hero-heading">WELCOME TO<br><span>THE ROAST ENGINE.</span></div>
      <div class="hero-description">
        An extremely unnecessary investigation of your college life.<br>
        11 questions. One detailed report. Absolutely no mercy.
      </div>
    </div>
    <div class="stat-row">
      <div class="stat"><strong>11</strong><span>QUESTIONS</span></div>
      <div class="stat"><strong>120+</strong><span>ROAST LINES</span></div>
      <div class="stat"><strong>01</strong><span>FINAL VERDICT</span></div>
    </div>
    """, unsafe_allow_html=True)
    name = st.text_input("ENTER YOUR NAME", value=st.session_state.student_name,
                         placeholder="Enter your name...")
    if st.button("START THE INVESTIGATION  →", use_container_width=True):
        if not name.strip():
            st.warning("Enter your name before starting the investigation.")
        else:
            st.session_state.student_name = name.strip()
            st.session_state.page = "quiz"
            st.rerun()

elif st.session_state.page == "quiz":
    i = st.session_state.question_number
    st.progress((i + 1) / len(questions))
    q = questions[i]
    st.markdown(f"""
    <div class="question-panel">
      <div class="question-number">QUESTION {i+1:02d}</div>
      <div class="question-text">{safe(q['question'])}</div>
    </div>
    """, unsafe_allow_html=True)

    key = f"choice_{i}"
    previous = st.session_state.answers[i]
    choice = st.radio("CHOOSE YOUR ANSWER", q["options"],
                      index=previous if previous is not None else None,
                      key=key, label_visibility="collapsed")
    selected = q["options"].index(choice) if choice is not None else None

    left, right = st.columns(2)
    with left:
        if i > 0 and st.button("← BACK", use_container_width=True):
            st.session_state.answers[i] = selected
            st.session_state.question_number -= 1
            st.rerun()
    with right:
        button_label = "SUBMIT FOR ANALYSIS  →" if i == len(questions)-1 else "NEXT QUESTION  →"
        if st.button(button_label, use_container_width=True):
            if selected is None:
                st.warning("Choose an option to continue.")
            else:
                st.session_state.answers[i] = selected
                if i < len(questions)-1:
                    st.session_state.question_number += 1
                else:
                    st.session_state.report = analyse_answers(st.session_state.answers, st.session_state.student_name)
                    st.session_state.page = "result"
                st.rerun()

elif st.session_state.page == "result":
    report = st.session_state.report
    st.progress(1.0)
    st.markdown('<div class="report-panel">', unsafe_allow_html=True)
    st.markdown(f'<div class="score-label">SUBJECT: {safe(report["student_name"]).upper()}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="report-score">{report["score"]}<span style="font-size:25px">/100</span></div>', unsafe_allow_html=True)
    st.markdown('<div class="score-label">COLLEGE CHAOS SCORE</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="verdict-title">{safe(report["title"])}</div>', unsafe_allow_html=True)
    st.markdown(f'<p class="report-copy" style="text-align:center">{safe(report["opening"])}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="report-copy">{safe(report["roast"])}</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.subheader("🔎 INVESTIGATION FINDINGS")
    for item in report["observations"]:
        st.markdown(f'<div class="roast-line">• {safe(item)}</div>', unsafe_allow_html=True)

    st.subheader("🔥 PERSONALIZED ROAST COLLECTION")
    for line in report["roasts"]:
        st.markdown(f'<div class="roast-line">{safe(line)}</div>', unsafe_allow_html=True)

    st.subheader("⚖️ FINAL VERDICT")
    st.markdown(f'<div class="final-verdict">{safe(report["judgement"])}<br><br><b>Case status:</b> Closed. Your academic decisions remain under investigation.</div>', unsafe_allow_html=True)

    st.markdown('<div class="small-muted">THIS IS A RULE-BASED, AI-INSPIRED ENTERTAINMENT QUIZ — NOT A REAL PSYCHOLOGICAL ASSESSMENT.</div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔥 ROAST AGAIN", use_container_width=True):
            st.session_state.question_number = 0
            st.session_state.answers = [None] * len(questions)
            st.session_state.page = "quiz"
            st.rerun()
    with col2:
        if st.button("↻ NEW INVESTIGATION", use_container_width=True):
            reset_app()

st.markdown('<div class="small-muted">THE ROAST ENGINE · BUILT WITH PYTHON & STREAMLIT</div>', unsafe_allow_html=True)
