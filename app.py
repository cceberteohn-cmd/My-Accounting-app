import streamlit as st
import random

# --- APP CONFIGURATION ---
st.set_page_config(page_title="ACCC271 Study Companion", page_icon="📚")

st.title("📚 ACCC271: Interactive Study Companion")
st.markdown("Practice scenarios based on **MPE Ltd**, **PSP Ltd**, and **HAC Ltd**.")

# --- DATA STORE ---
# I have pre-loaded the logic from your specific uploaded papers here.
study_data = [
    {
        "id": 1,
        "topic": "Conceptual Framework (Assets)",
        "scenario": "MPE Ltd Agreement (N95 Patent)",
        "question": "Does MPE Ltd 'control' the patent for the N95 respirator? Explain why based on the agreement.",
        "answer": "Yes. Control exists because:\n1. MPE has the ability to direct the use of the patent (exclusive use for 6 years).\n2. MPE obtains the economic benefits (sales income) flowing from it.",
        "source_context": "MPE signed an agreement to pay R1.2m for the patent to use in production for 6 years."
    },
    {
        "id": 2,
        "topic": "Conceptual Framework (Recognition)",
        "scenario": "PSP Ltd (Advertising Boards)",
        "question": "Do the advertising boards meet the RECOGNITION criteria for an asset?",
        "answer": "No. While the cost is known (R150,000), the 'Probability of Inflow' is uncertain. Decisions of buyers cannot be controlled, so the economic benefit is highly uncertain.",
        "source_context": "Marketing put up boards for R150k. However, future sales depend on customer behavior, which is uncertain."
    },
    {
        "id": 3,
        "topic": "Inventory (IAS 2)",
        "scenario": "HAC Ltd (Abnormal Waste)",
        "question": "How should the R5,800 of abnormal waste and the R2,000 labour on wasted units be treated?",
        "answer": "They must be expensed immediately. They are NOT included in the cost of inventory because they represent abnormal inefficiency.",
        "source_context": "Waste was due to a new worker's inexperience (abnormal)."
    },
    {
        "id": 4,
        "topic": "Leases (IFRS 16)",
        "scenario": "UJNS Hospital (MRI Machine)",
        "question": "Why can the nursing staff NOT be recognized as an asset?",
        "answer": "Because the entity does not have CONTROL. The hospital cannot prevent staff from leaving (they can resign with notice), so they do not have the exclusive right to the future economic benefits.",
        "source_context": "Nursing staff have contracts but can resign with 2 months notice."
    }
]

# --- SIDEBAR NAVIGATION ---
mode = st.sidebar.radio("Select Mode:", ["Study Mode (Flashcards)", "Quiz Mode"])

# --- MODE: STUDY (FLASHCARDS) ---
if mode == "Study Mode (Flashcards)":
    st.header("📖 Concept Review")
    st.write("Click the button to get a random concept from your papers.")
    
    if st.button("Pick a Card"):
        card = random.choice(study_data)
        st.info(f"**Topic:** {card['topic']}")
        st.subheader(card['scenario'])
        st.write("---")
        st.success(f"**Answer/Principle:**\n\n{card['answer']}")
        st.caption(f"Source Context: {card['source_context']}")

# --- MODE: QUIZ ---
elif mode == "Quiz Mode":
    st.header("✍️ Practice Quiz")
    
    # Initialize session state to keep track of the current question
    if 'q_index' not in st.session_state:
        st.session_state.q_index = 0

    q = study_data[st.session_state.q_index]

    st.write(f"**Scenario:** {q['scenario']}")
    st.write(f"**Question:** {q['question']}")

    with st.form(key='my_form'):
        user_answer = st.text_area("Type your argument here:")
        submit_button = st.form_submit_button(label='Submit Answer')

    if submit_button:
        st.write("---")
        st.markdown("### 📝 Memo Comparison")
        st.write("Your Answer:", user_answer)
        st.warning(f"**Official Memo Argument:**\n{q['answer']}")
        st.caption(f"Source: {q['source_context']}")
        
    if st.button("Next Question"):
        if st.session_state.q_index < len(study_data) - 1:
            st.session_state.q_index += 1
        else:
            st.session_state.q_index = 0
        st.rerun()

st.sidebar.markdown("---")
st.sidebar.info("Study Companion Loaded.")
