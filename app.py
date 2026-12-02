
import streamlit as st
import html
from pathlib import Path

from questions import questions
from analyzer import analyse_answers


# ==========================================
# 1. PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="THE ROAST ENGINE",
    page_icon="🔥",
    layout="wide"
)


# ==========================================
# 2. LOAD CSS
# ==========================================

css_file = Path(__file__).parent / "style.css"

with open(css_file, "r", encoding="utf-8") as file:
    st.html(f"<style>{file.read()}</style>")


# ==========================================
# 3. ADDITIONAL DESIGN
# ==========================================

st.html("""
<style>

/* MAIN LAYOUT */

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
}

/* WELCOME PANEL */

.hero-panel {
    background: linear-gradient(135deg, #351719, #171116);
    border: 1px solid #91443a;
    border-radius: 22px;
    padding: 45px 25px;
    margin: 25px 0;
    text-align: center;
    box-shadow: 0 10px 40px #00000066;
}

.hero-icon {
    font-size: 65px;
    margin-bottom: 15px;
}

.hero-heading {
    color: #ff6549;
    font-size: 38px;
    font-weight: 1000;
    letter-spacing: 2px;
}

.hero-description {
    color: #ffffff;
    font-size: 19px;
    line-height: 1.9;
    margin-top: 18px;
}

/* OVERVIEW CARDS */

.visual-card {
    background: linear-gradient(145deg, #291a1c, #171419);
    border: 1px solid #63332f;
    border-radius: 16px;
    padding: 25px 12px;
    text-align: center;
    margin-bottom: 15px;
}

.visual-icon {
    font-size: 38px;
}

.visual-heading {
    color: #ff795e;
    font-size: 18px;
    font-weight: 900;
    margin: 10px 0;
}

.visual-description {
    color: #e4d2d2;
    font-size: 14px;
}

/* QUESTION OPTIONS */

.stRadio > label {
    color: #ffffff !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

.stRadio div[role="radiogroup"] {
    gap: 13px !important;
}

.stRadio div[role="radiogroup"] label {
    background: #29202a !important;
    border: 1px solid #895047 !important;
    border-radius: 14px !important;
    padding: 18px 20px !important;
    margin-bottom: 8px !important;
    opacity: 1 !important;
    transition: 0.2s ease !important;
}

/* OPTION TEXT */

.stRadio div[role="radiogroup"] label p,
.stRadio div[role="radiogroup"] label span,
.stRadio div[role="radiogroup"] label div {
    color: #ffffff !important;
    font-size: 18px !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* OPTION HOVER */

.stRadio div[role="radiogroup"] label:hover {
    background: #452329 !important;
    border-color: #ff765c !important;
}

/* SELECTED OPTION */

.stRadio div[role="radiogroup"] label:has(input:checked) {
    background: #542629 !important;
    border: 2px solid #ff684d !important;
}

/* RADIO CIRCLE */

.stRadio input {
    accent-color: #ff6045 !important;
}

/* REPORT PANEL */

.report-panel {
    background: linear-gradient(135deg, #32191c, #171216);
    border: 1px solid #824039;
    border-radius: 20px;
    padding: 35px 20px;
    text-align: center;
    margin: 20px 0;
}

.report-label {
    color: #e5c3be;
    font-size: 13px;
    font-weight: bold;
    letter-spacing: 3px;
}

.score-number {
    color: #ff6749;
    font-size: 95px;
    font-weight: 1000;
    text-shadow: 0 0 25px #ff503855;
}

.score-caption {
    color: #ffffff;
    font-size: 18px;
    font-weight: bold;
}

.report-divider {
    height: 1px;
    background: #66332e;
    margin: 25px 0;
}

/* ROAST CARDS */

.roast-item {
    background: linear-gradient(120deg, #261719, #19151a);
    border: 1px solid #65342f;
    border-left: 5px solid #ff5b42;
    border-radius: 13px;
    padding: 20px;
    margin: 14px 0;
    color: #ffffff;
    font-size: 19px;
    line-height: 1.7;
}

/* OBSERVATIONS */

.observation-item {
    background: #20191e;
    border: 1px solid #49302f;
    border-radius: 12px;
    padding: 18px;
    margin: 12px 0;
    color: #ffffff;
    font-size: 17px;
}

/* FINAL VERDICT */

.verdict-heading {
    font-size: 35px;
    font-weight: 1000;
    color: #ff6749;
    text-align: center;
    margin: 15px 0;
}

.verdict-box {
    background: linear-gradient(130deg, #481e1c, #251417);
    border: 1px solid #a84739;
    border-left: 7px solid #ff593f;
    border-radius: 16px;
    padding: 30px;
    margin: 20px 0;
    color: #ffffff;
    font-size: 22px;
    font-weight: 800;
    line-height: 1.8;
}

/* SYSTEM LABEL */

.system-label {
    color: #ff8065;
    font-size: 14px;
    font-weight: 900;
    letter-spacing: 3px;
}

/* FOOTER */

.footer-text {
    color: #c0a6a6;
    font-size: 13px;
    text-align: center;
    letter-spacing: 2px;
    padding: 25px;
}

/* PROGRESS BAR */

.stProgress > div > div {
    background: linear-gradient(90deg, #ff382e, #ff9a52);
}

/* MOBILE */

@media (max-width: 700px) {

    .hero-heading {
        font-size: 27px;
    }

    .score-number {
        font-size: 65px;
    }

    .verdict-box {
        font-size: 18px;
    }

}

</style>
""")


# ==========================================
# 4. HTML DISPLAY HELPER
# ==========================================

def show_html(content):
    st.html(content)


# ==========================================
# 5. SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "welcome"

if "student_name" not in st.session_state:
    st.session_state.student_name = ""

if "question_number" not in st.session_state:
    st.session_state.question_number = 0

if "answers" not in st.session_state:
    st.session_state.answers = [-1] * len(questions)

if "report" not in st.session_state:
    st.session_state.report = None


# ==========================================
# 6. WEBSITE HEADER
# ==========================================

show_html("""
<div class="main-title">🔥 THE ROAST ENGINE</div>

<div class="subtitle">
    YOUR COLLEGE LIFE. OUR INVESTIGATION.
</div>
""")


# ==========================================
# 7. WELCOME PAGE
# ==========================================

if st.session_state.page == "welcome":

    show_html("""
    <div class="hero-panel">

        <div class="hero-icon">🔥 🧠 🔥</div>

        <div class="hero-heading">
            WELCOME TO THE ROAST ENGINE.
        </div>

        <div class="hero-description">
            An extremely unnecessary investigation
            of your college life.<br>
            11 questions. One detailed report.<br>
            Absolutely no mercy.
        </div>

    </div>
    """)

    show_html("""
    <div class="section-title">
        SYSTEM OVERVIEW
    </div>
    """)

    col1, col2, col3 = st.columns(3)

    with col1:

        show_html("""
        <div class="visual-card">
            <div class="visual-icon">📝</div>
            <div class="visual-heading">11 QUESTIONS</div>
            <div class="visual-description">
                Your choices will be investigated.
            </div>
        </div>
        """)

    with col2:

        show_html("""
        <div class="visual-card">
            <div class="visual-icon">🎯</div>
            <div class="visual-heading">120+ ROASTS</div>
            <div class="visual-description">
                A collection of academic insults.
            </div>
        </div>
        """)

    with col3:

        show_html("""
        <div class="visual-card">
            <div class="visual-icon">📊</div>
            <div class="visual-heading">FINAL REPORT</div>
            <div class="visual-description">
                Your college personality exposed.
            </div>
        </div>
        """)

    st.write("")

    show_html("""
    <div class="section-title">
        IDENTIFY YOURSELF
    </div>
    """)

    name = st.text_input(
        "ENTER YOUR NAME",
        placeholder="Enter your name..."
    )

    st.warning(
        "⚠️ WARNING: Your self-respect may not survive this investigation."
    )

    if st.button("🔥 INITIATE INVESTIGATION", use_container_width=True):

        if name.strip():

            st.session_state.student_name = name.strip()
            st.session_state.page = "quiz"
            st.session_state.question_number = 0
            st.rerun()

        else:

            st.warning("Please enter a name first.")


# ==========================================
# 8. QUESTION PAGE
# ==========================================

elif st.session_state.page == "quiz":

    number = st.session_state.question_number
    current_question = questions[number]

    st.progress(number / len(questions))

    show_html("""
    <div class="system-label">
        🔴 LIVE INTERROGATION
    </div>

    <div class="section-title">
        CHOOSE YOUR ANSWER
    </div>
    """)

    show_html(f"""
    <div class="question-text">
        {html.escape(current_question["question"])}
    </div>
    """)

    selected_answer = st.radio(
        "Choose your answer",
        current_question["options"],
        key=f"answer_{number}",
        label_visibility="collapsed"
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        if number > 0:

            if st.button("← BACK", use_container_width=True):

                st.session_state.question_number -= 1
                st.rerun()

    with col2:

        if number < len(questions) - 1:
            button_text = "NEXT QUESTION →"
        else:
            button_text = "SUBMIT FOR ANALYSIS 🔥"

        if st.button(button_text, use_container_width=True):

            answer_index = current_question["options"].index(
                selected_answer
            )

            st.session_state.answers[number] = answer_index

            if number < len(questions) - 1:

                st.session_state.question_number += 1

            else:

                st.session_state.report = analyse_answers(
                    st.session_state.answers,
                    st.session_state.student_name
                )

                st.session_state.page = "result"

            st.rerun()


# ==========================================
# 9. RESULT PAGE
# ==========================================

elif st.session_state.page == "result":

    report = st.session_state.report
    personality = report["personality"]

    safe_name = html.escape(str(report["name"]).upper())
    safe_title = html.escape(str(personality["title"]))
    safe_weakest = html.escape(str(report["weakest"]))

    st.progress(1.0)

    show_html("""
    <div class="system-label">
        🟢 ANALYSIS SUCCESSFUL
    </div>

    <div class="report-title">
        INVESTIGATION COMPLETE
    </div>
    """)

    # SCORE PANEL

    show_html(f"""
    <div class="report-panel">

        <div class="report-label">
            OFFICIAL SUBJECT RECORD
        </div>

        <div class="report-divider"></div>

        <div class="report-subtitle">
            {safe_name}
        </div>

        <div class="score-number">
            {report["score"]}<span style="font-size:35px;">/100</span>
        </div>

        <div class="score-caption">
            ACADEMIC CHAOS SCORE
        </div>

        <div class="report-divider"></div>

        <div class="report-label">
            PERSONALITY IDENTIFICATION
        </div>

        <div class="verdict-heading">
            {safe_title}
        </div>

    </div>
    """)

    # PERSONALITY ANALYSIS

    show_html("""
    <div class="section-title">
        🧠 PERSONALITY ANALYSIS
    </div>
    """)

    show_html(f"""
    <div class="roast-card">
        <p class="roast-text">
            {html.escape(str(personality["opening"]))}
        </p>
    </div>

    <div class="verdict-box">
        {html.escape(str(personality["roast"]))}
    </div>
    """)

    # WEAKEST CATEGORY

    show_html("""
    <div class="section-title">
        🎯 WEAKEST CATEGORY
    </div>
    """)

    show_html(f"""
    <div class="verdict-box">
        {safe_weakest}
    </div>
    """)

    # PERSONAL ROASTS

    show_html("""
    <div class="section-title">
        🔥 PERSONAL ROAST COLLECTION
    </div>
    """)

    for roast in report["roasts"]:

        show_html(f"""
        <div class="roast-item">
            🔥 {html.escape(str(roast))}
        </div>
        """)

    # OBSERVATIONS

    show_html("""
    <div class="section-title">
        📋 OFFICIAL INVESTIGATION REPORT
    </div>
    """)

    for observation in report["observations"]:

        show_html(f"""
        <div class="observation-item">
            🔎 {html.escape(str(observation))}
        </div>
        """)

    # FINAL JUDGEMENT

    show_html("""
    <div class="section-title">
        ⚖️ FINAL JUDGEMENT
    </div>
    """)

    show_html(f"""
    <div class="verdict-box">
        {html.escape(str(personality["judgement"]))}
    </div>
    """)

    show_html("""
    <div class="report-panel">

        <div class="hero-icon">💀</div>

        <div class="hero-heading">
            CASE CLOSED.
        </div>

        <div class="hero-description">
            SELF-RESPECT NOT FOUND.<br>
            THE ROAST ENGINE HAS SPOKEN.
        </div>

    </div>
    """)

    st.write("")

    # ROAST AGAIN

    if st.button("🔥 ROAST ME AGAIN", use_container_width=True):

        st.session_state.report = analyse_answers(
            st.session_state.answers,
            st.session_state.student_name
        )

        st.rerun()

    # START NEW INVESTIGATION

    if st.button("↻ START NEW INVESTIGATION", use_container_width=True):

        for i in range(len(questions)):

            key = f"answer_{i}"

            if key in st.session_state:
                del st.session_state[key]

        st.session_state.page = "welcome"
        st.session_state.question_number = 0
        st.session_state.answers = [-1] * len(questions)
        st.session_state.report = None
        st.session_state.student_name = ""

        st.rerun()


# ==========================================
# 10. FOOTER
# ==========================================

show_html("""
<div class="footer-text">
    THE ROAST ENGINE | BUILT WITH PYTHON |
    NO STUDENT WAS SPARED
</div>
""")
