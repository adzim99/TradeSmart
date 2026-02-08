import streamlit as st
import json
import os
from dotenv import load_dotenv
from openai import OpenAI

st.set_page_config(
    page_title="TradeSmart",
    page_icon="📈",
)

load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)

ASSESSMENT_QUESTIONS = [
    {
        "question": "Question 1. What is your trading experience?",
        "options": [
            "Never traded",
            "Practice account only",
            "Occasional real trading",
            "Regular real trading"
        ]
    },
    {
        "question": "Question 2. Which market interests you?",
        "options": [
            "Exploring options",
            "Bursa Malaysia stocks",
            "Foreign exchange",
            "Cryptocurrency"
        ]
    },
    {
        "question": "Question 3. How do you prefer learning?",
        "options": [
            "Step by step explanations",
            "Visual charts",
            "Real examples",
            "Interactive scenarios"
        ]
    },
    {
        "question": "Question 4. You risk RM50 to gain RM150. Risk to reward ratio?",
        "options": [
            "3:1",
            "50:150",
            "1:3"
        ],
        "answer": "1:3"
    },
    {
        "question": "Question 5. Main purpose of stop loss order?",
        "options": [
            "Stop new trades",
            "Set profit target",
            "Exit at loss limit"
        ],
        "answer": "Exit at loss limit"
    },
    {
        "question": "Question 6. RM10,000 capital, 1% risk per trade. Amount?",
        "options": [
            "RM10",
            "RM1,000",
            "RM100"
        ],
        "answer": "RM100"
    },
    {
        "question": "Question 7. Price breaks resistance then drops. This is?",
        "options": [
            "Confirmed breakout",
            "Support level",
            "Bull trap"
        ],
        "answer": "Bull trap"
    },
    {
        "question": "Question 8. Position sizing refers to?",
        "options": [
            "Total trades placed",
            "Trade duration",
            "Capital per trade"
        ],
        "answer": "Capital per trade"
    },
    {
        "question": "Question 9. When increase position size?",
        "options": [
            "After losing trade",
            "When feeling confident",
            "After consistent profits"
        ],
        "answer": "After consistent profits"
    },
    {
        "question": "Question 10. Main goal in learning trading?",
        "options": [
            "Understand markets",
            "Generate income",
            "Build wealth",
            "Explore career"
        ]
    }
]


def explain_concept(question: str, level: str) -> str:
    """Generate explanation for question based on trader level."""
    system_prompt = f"You are a trading tutor. Explain for {level} level traders. Maximum 99 words. Use English language only with Malaysian context."
    
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ],
        temperature=0.7
    )
    
    return response.choices[0].message.content


def generate_scenario(level: str, market: str) -> dict:
    """Create trading scenario based on level and market."""
    prompt = f"Create {market} scenario for {level} traders. Return JSON: title (string), description (50 words max), options (3 objects with choice and outcome, each 99 words max). Use English language only with Malaysian context. No markdown."
    
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": "Generate trading scenarios as valid JSON only."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.8
    )
    
    content = response.choices[0].message.content.strip()
    content = content.replace("```json", "").replace("```", "").strip()
    return json.loads(content)


def evaluate_assessment(answers: dict) -> dict:
    """Calculate score and determine trader level."""
    correct = sum(
        1 for i, q in enumerate(ASSESSMENT_QUESTIONS)
        if "answer" in q and answers.get(f"q_{i}") == q["answer"]
    )
    total = sum(1 for q in ASSESSMENT_QUESTIONS if "answer" in q)
    
    if correct >= 5:
        level = "Advanced"
    elif correct >= 3:
        level = "Intermediate"
    else:
        level = "Beginner"
    
    return {
        "level": level,
        "score": correct,
        "total": total,
        "style": answers.get("q_2"),
        "goal": answers.get("q_9"),
        "market": answers.get("q_1")
    }


def display_assessment():
    """Display assessment questions and process submission."""
    st.header("Trading Knowledge Assessment")
    st.write("Answer these questions to personalise your learning.")
    
    answers = {}
    for i, q in enumerate(ASSESSMENT_QUESTIONS):
        answers[f"q_{i}"] = st.radio(q["question"], q["options"], key=f"q_{i}")
    
    if st.button("Submit Assessment", type="primary"):
        st.session_state.profile = evaluate_assessment(answers)
        st.session_state.scenarios = []
        st.session_state.current_scenario = 0
        st.session_state.messages = []
        st.rerun()


def display_scenario():
    """Display current scenario with decision points."""
    current = st.session_state.current_scenario
    profile = st.session_state.profile
    
    if current >= len(st.session_state.scenarios):
        with st.spinner("Generating scenario..."):
            scenario = generate_scenario(profile["level"], profile["market"])
            st.session_state.scenarios.append(scenario)
    
    scenario = st.session_state.scenarios[current]
    
    st.subheader(f"Scenario {current + 1}: {scenario.get('title', 'Trading Challenge')}")
    st.write(scenario.get("description", ""))
    
    options = scenario.get("options", [])
    if not options:
        st.error("Scenario generation failed. Try next scenario.")
        if st.button("Generate New Scenario"):
            st.session_state.current_scenario += 1
            st.rerun()
        return
    
    choices = [opt.get("choice", f"Option {i+1}") for i, opt in enumerate(options)]
    selected = st.radio("Choose your action:", choices, key=f"action_{current}")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("Explain Outcome", use_container_width=True):
            selected_option = next((opt for opt in options if opt.get("choice") == selected), None)
            if selected_option:
                outcome = selected_option.get("outcome", selected_option.get("consequence", "No outcome available"))
                st.info(outcome)
    
    with col2:
        if st.button("Next Scenario", type="primary", use_container_width=True):
            st.session_state.current_scenario += 1
            st.rerun()


def display_chat():
    """Display chat interface with AI tutor."""
    with st.expander("Ask Trading Tutor", expanded=False):
        for msg in st.session_state.messages:
            role = "You" if msg["role"] == "user" else "Tutor"
            st.write(f"**{role}:** {msg['content']}")
        
        question = st.text_input("Ask your question:", key="chat_input", placeholder="e.g., What is trading?")
        
        if st.button("Send", use_container_width=True) and question.strip():
            st.session_state.messages.append({"role": "user", "content": question})
            explanation = explain_concept(question, st.session_state.profile["level"])
            st.session_state.messages.append({"role": "tutor", "content": explanation})
            st.rerun()


def display_insights():
    """Display trader progress and profile."""
    profile = st.session_state.profile
    completed = st.session_state.current_scenario
    
    st.divider()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Level", profile["level"])
    with col2:
        st.metric("Score", f"{profile['score']}/{profile['total']}")
    with col3:
        st.metric("Scenarios", completed)

def display_dashboard():
    """Display main dashboard with learning module and chat."""
    display_scenario()
    display_chat()
    display_insights()


def main():
    """Main application entry point."""
    st.title("Personalised Trading Education")
    st.write("Learn trading through adaptive scenarios tailored to your level.")
    
    if "profile" in st.session_state:
        display_dashboard()
    else:
        display_assessment()


if __name__ == "__main__":
    main()
