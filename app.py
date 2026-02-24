import streamlit as st
from services.pdf_extractor import PDFExtractor
from services.chunker import TextChunker
from services.question_generator import QuestionGenerator
from data.repository import QuestionRepository

st.set_page_config(page_title="Reborn AI", layout="wide")

repo = QuestionRepository()

st.title("🧠 Reborn - Deep Learning Exam Engine")

tab1, tab2 = st.tabs(["Upload", "Practice"])

# =====================================================
# TAB 1 — PDF UPLOAD & QUESTION GENERATION
# =====================================================
with tab1:

    file = st.file_uploader("Upload Deep Learning PDF", type="pdf")

    if file:
        extractor = PDFExtractor()
        chunker = TextChunker()
        generator = QuestionGenerator()

        text = extractor.extract(file)
        chunks = chunker.chunk(text)

        st.info("Generating questions...")

        for chunk in chunks[:3]:
            question = generator.generate(chunk)
            repo.save(question)

        st.success("Questions generated successfully!")


# =====================================================
# TAB 2 — PRACTICE / EXAM SESSION ENGINE
# =====================================================
with tab2:

    # --------------------------------------------
    # Initialize session state if not existing
    # --------------------------------------------
    if "exam" not in st.session_state:
        st.session_state.exam = {
            "questions": [],
            "current_index": 0,
            "answers": {},
            "started": False,
            "finished": False
        }

    exam = st.session_state.exam

    # --------------------------------------------
    # START SCREEN
    # --------------------------------------------
    if not exam["started"]:

        num_questions = st.number_input(
            "How many questions?",
            min_value=1,
            max_value=20,
            value=5
        )

        if st.button("Start Exam"):

            questions = []

            for _ in range(num_questions):
                q = repo.get_random()
                if q:
                    questions.append(q)

            if not questions:
                st.warning("No questions available in the database.")
            else:
                exam["questions"] = questions
                exam["current_index"] = 0
                exam["answers"] = {}
                exam["started"] = True
                exam["finished"] = False
                st.rerun()

    # --------------------------------------------
    # EXAM IN PROGRESS
    # --------------------------------------------
    elif exam["started"] and not exam["finished"]:

        current = exam["current_index"]
        total = len(exam["questions"])
        question = exam["questions"][current]

        st.subheader(f"Question {current + 1} / {total}")
        st.write(question.statement)

        # Preserve previously selected answer
        saved_answer = exam["answers"].get(current)

        selected_index = (
            question.options.index(saved_answer)
            if saved_answer in question.options
            else None
        )

        with st.form(key=f"form_{current}"):

            choice = st.radio(
                "Choose:",
                question.options,
                index=selected_index
            )

            submitted = st.form_submit_button("Save Answer")

            if submitted:
                exam["answers"][current] = choice

        col1, col2, col3 = st.columns(3)

        # Previous question
        with col1:
            if st.button("Previous") and current > 0:
                exam["current_index"] -= 1
                st.rerun()

        # Next question
        with col2:
            if st.button("Next") and current < total - 1:
                exam["current_index"] += 1
                st.rerun()

        # Finish exam
        with col3:
            if st.button("Finish Exam"):
                exam["finished"] = True
                st.rerun()

    # --------------------------------------------
    # RESULT SCREEN
    # --------------------------------------------
    elif exam["finished"]:

        correct = 0
        wrong_questions = []

        total = len(exam["questions"])

        # Evaluate answers
        for i, q in enumerate(exam["questions"]):

            selected = exam["answers"].get(i)

            if selected is None:
                wrong_questions.append(q)
                continue

            try:
                selected_index = q.options.index(selected)
            except ValueError:
                wrong_questions.append(q)
                continue

            if str(selected_index) == str(q.correct_answer):
                correct += 1
            else:
                wrong_questions.append(q)

        score = (correct / total) * 100

        st.success(f"Final Score: {score:.2f}%")
        st.write(f"Correct answers: {correct} / {total}")

        # Show number of wrong questions
        if wrong_questions:
            st.error(f"You missed {len(wrong_questions)} questions.")

        # Review only wrong questions
        if wrong_questions:
            if st.button("Review Wrong Questions"):
                exam["questions"] = wrong_questions
                exam["current_index"] = 0
                exam["answers"] = {}
                exam["finished"] = False
                st.rerun()

        # Restart full exam
        if st.button("Restart Exam"):
            exam["started"] = False
            exam["finished"] = False
            exam["questions"] = []
            exam["answers"] = {}
            exam["current_index"] = 0
            st.rerun()