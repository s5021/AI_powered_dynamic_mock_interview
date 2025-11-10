import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv
import json
from datetime import datetime

# Load environment variables
load_dotenv()

# Initialize Groq client
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Page configuration
st.set_page_config(
    page_title="AI Mock Interviewer Pro",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Custom CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700;800&display=swap');
    
    * {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
    }
    
    .main-header {
        font-size: 4rem;
        font-weight: 800;
        text-align: center;
        background: linear-gradient(135deg, #ffffff 0%, #e0e7ff 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        letter-spacing: -2px;
        text-shadow: 0 0 30px rgba(255,255,255,0.3);
        animation: fadeInDown 1s ease;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .sub-header {
        font-size: 1.3rem;
        text-align: center;
        color: #e0e7ff;
        margin-bottom: 3rem;
        font-weight: 300;
        animation: fadeIn 1.5s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
        animation: slideUp 0.6s ease;
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 48px rgba(0, 0, 0, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.4);
    }
    
    .question-box {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.2) 0%, rgba(168, 85, 247, 0.2) 100%);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        border: 2px solid rgba(255, 255, 255, 0.3);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        animation: pulse 2s ease infinite;
    }
    
    @keyframes pulse {
        0%, 100% {
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        }
        50% {
            box-shadow: 0 8px 48px rgba(99, 102, 241, 0.4);
        }
    }
    
    .question-box h3 {
        color: #ffffff;
        font-size: 1.5rem;
        font-weight: 700;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .question-box p {
        color: #e0e7ff;
        font-size: 1.2rem;
        line-height: 1.8;
        font-weight: 400;
    }
    
    .feedback-box {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.2) 0%, rgba(5, 150, 105, 0.2) 100%);
        backdrop-filter: blur(10px);
        padding: 2rem;
        border-radius: 20px;
        border: 2px solid rgba(16, 185, 129, 0.4);
        margin: 2rem 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
        animation: slideIn 0.5s ease;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateX(-30px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    .feedback-box h3 {
        color: #ffffff;
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .feedback-box p, .feedback-box div {
        color: #d1fae5;
        line-height: 1.8;
    }
    
    .welcome-card {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2.5rem;
        text-align: center;
        border: 1px solid rgba(255, 255, 255, 0.3);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.15);
        transition: all 0.3s ease;
        height: 100%;
    }
    
    .welcome-card:hover {
        transform: translateY(-10px) scale(1.02);
        box-shadow: 0 16px 48px rgba(0, 0, 0, 0.25);
    }
    
    .welcome-card h3 {
        color: #6366f1;
        font-size: 1.8rem;
        font-weight: 700;
        margin-bottom: 1rem;
    }
    
    .welcome-card p {
        color: #64748b;
        font-size: 1.1rem;
        line-height: 1.6;
    }
    
    .feature-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        display: block;
    }
    
    .info-box {
        background: linear-gradient(135deg, rgba(245, 158, 11, 0.2) 0%, rgba(217, 119, 6, 0.2) 100%);
        backdrop-filter: blur(10px);
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid rgba(245, 158, 11, 0.4);
        margin: 1.5rem 0;
        color: #fef3c7;
        box-shadow: 0 4px 16px rgba(0, 0, 0, 0.1);
    }
    
    .info-box h4 {
        color: #ffffff;
        font-weight: 700;
        margin-bottom: 0.8rem;
    }
    
    .info-box ol, .info-box ul {
        color: #fef3c7;
        line-height: 1.8;
    }
    
    /* Custom Buttons */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
        color: white;
        border-radius: 12px;
        padding: 0.8rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        border: none;
        box-shadow: 0 4px 16px rgba(99, 102, 241, 0.4);
        transition: all 0.3s ease;
        letter-spacing: 0.5px;
    }
    
    .stButton>button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 24px rgba(99, 102, 241, 0.6);
        background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
    }
    
    .stButton>button:active {
        transform: translateY(-1px);
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(99, 102, 241, 0.95) 0%, rgba(139, 92, 246, 0.95) 100%);
        backdrop-filter: blur(10px);
    }
    
    [data-testid="stSidebar"] * {
        color: white !important;
    }
    
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: white !important;
        font-weight: 700 !important;
    }
    
    /* Text Input Styling */
    .stTextArea textarea {
        background: white !important;
        border: 2px solid rgba(99, 102, 241, 0.3) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
        font-size: 1.05rem !important;
        color: #1f2937 !important;
        transition: all 0.3s ease !important;
        font-weight: 400 !important;
        line-height: 1.6 !important;
    }
    
    .stTextArea textarea:focus {
        border: 2px solid #6366f1 !important;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2) !important;
        background: white !important;
        color: #1f2937 !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #9ca3af !important;
        opacity: 1 !important;
    }
    
    /* Text Area Label */
    .stTextArea label {
        color: white !important;
        font-weight: 600 !important;
        font-size: 1.1rem !important;
        margin-bottom: 0.5rem !important;
    }
    
    /* Progress Bar */
    .stProgress > div > div {
        background: linear-gradient(90deg, #10b981 0%, #059669 100%);
        border-radius: 10px;
        height: 12px;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        font-weight: 800 !important;
        color: white !important;
    }
    
    [data-testid="stMetricLabel"] {
        font-size: 1rem !important;
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 10px;
        color: white !important;
        font-weight: 600;
    }
    
    /* Success/Info Messages */
    .stSuccess, .stInfo {
        background: rgba(16, 185, 129, 0.2);
        backdrop-filter: blur(10px);
        border-left: 4px solid #10b981;
        border-radius: 10px;
        color: #d1fae5 !important;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
        margin: 2rem 0;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        color: rgba(255, 255, 255, 0.8);
        font-size: 1rem;
        margin-top: 3rem;
    }
    
    .footer a {
        color: #a5b4fc;
        text-decoration: none;
        font-weight: 600;
        transition: color 0.3s ease;
    }
    
    .footer a:hover {
        color: #ffffff;
    }
    
    /* Loading Animation */
    .stSpinner > div {
        border-top-color: #6366f1 !important;
    }
    
    /* Caption */
    .caption {
        color: rgba(255, 255, 255, 0.7);
        text-align: center;
        font-size: 0.95rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Role descriptions for AI context
ROLE_CONTEXTS = {
    "Machine Learning Engineer": """You are interviewing for a Machine Learning Engineer position. 
    Focus on: ML algorithms, model training/evaluation, feature engineering, deployment, MLOps, 
    deep learning, optimization techniques, and practical ML problem-solving.""",
    
    "Data Scientist": """You are interviewing for a Data Scientist position.
    Focus on: statistical analysis, data exploration, A/B testing, hypothesis testing, 
    data visualization, business metrics, SQL, and communication of insights.""",
    
    "NLP Engineer": """You are interviewing for an NLP Engineer position.
    Focus on: transformer architectures, LLMs, embeddings, tokenization, sequence models,
    text processing, named entity recognition, and NLP evaluation metrics.""",
    
    "Computer Vision Engineer": """You are interviewing for a Computer Vision Engineer position.
    Focus on: CNNs, object detection (YOLO, R-CNN), image segmentation, transfer learning,
    data augmentation, real-time processing, and CV evaluation metrics.""",
    
    "Python Developer": """You are interviewing for a Python Developer position.
    Focus on: Python fundamentals, OOP, data structures, algorithms, best practices,
    testing, debugging, performance optimization, and popular frameworks.""",
    
    "Deep Learning Engineer": """You are interviewing for a Deep Learning Engineer position.
    Focus on: neural network architectures, training techniques, backpropagation, regularization,
    optimization algorithms, GPU computing, and framework expertise (PyTorch/TensorFlow)."""
}

# System prompts
QUESTION_GENERATOR_PROMPT = """You are an experienced technical interviewer conducting a {role} interview.

Context: {context}

Interview Progress:
- Questions asked: {num_questions}
- Previous questions and answers: {history}

Your task: Generate the next interview question that:
1. Is relevant to the {role} position
2. Builds naturally on previous answers (if any)
3. Tests different aspects of knowledge progressively
4. Ranges from fundamental to advanced topics
5. Is clear and specific

CRITICAL: Return ONLY the question text, nothing else. No preamble, no labels, just the question."""

EVALUATOR_PROMPT = """You are an experienced technical interviewer evaluating a candidate's answer.

Question: {question}
Candidate's Answer: {answer}

Provide constructive feedback with:
1. **Correctness** (Is the answer accurate?)
2. **Completeness** (Did they cover key points?)
3. **Clarity** (Was it well-explained?)
4. **Depth** (Level of understanding shown)
5. **Score** (X/10)
6. **Suggestions** (What could be improved?)

Be encouraging but honest. Format your response clearly with sections."""

# Initialize session state
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'question_count' not in st.session_state:
    st.session_state.question_count = 0
if 'interview_started' not in st.session_state:
    st.session_state.interview_started = False
if 'selected_role' not in st.session_state:
    st.session_state.selected_role = None
if 'scores' not in st.session_state:
    st.session_state.scores = []
if 'current_question' not in st.session_state:
    st.session_state.current_question = None
if 'waiting_for_answer' not in st.session_state:
    st.session_state.waiting_for_answer = False
if 'max_questions' not in st.session_state:
    st.session_state.max_questions = 8

def get_ai_response(messages, system_prompt, temperature=0.7):
    """Get response from Groq API"""
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": messages}
            ],
            model="llama-3.3-70b-versatile",
            temperature=temperature,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def generate_next_question(role, history, num_questions):
    """Generate next interview question based on context"""
    context = ROLE_CONTEXTS.get(role, "")
    
    history_text = ""
    if history:
        for i, item in enumerate(history[-3:], 1):
            history_text += f"\nQ{i}: {item.get('question', '')}\nA{i}: {item.get('answer', '')}\n"
    else:
        history_text = "This is the first question."
    
    prompt = QUESTION_GENERATOR_PROMPT.format(
        role=role,
        context=context,
        num_questions=num_questions,
        history=history_text
    )
    
    question = get_ai_response("", prompt, temperature=0.8)
    return question.strip()

def evaluate_answer(question, answer):
    """Evaluate the candidate's answer"""
    prompt = EVALUATOR_PROMPT.format(question=question, answer=answer)
    return get_ai_response("", prompt)

def extract_score(feedback):
    """Extract numerical score from feedback"""
    try:
        import re
        patterns = [r'(\d+)\s*/\s*10', r'(\d+)\s+out of\s+10', r'score[:\s]+(\d+)']
        for pattern in patterns:
            match = re.search(pattern, feedback, re.IGNORECASE)
            if match:
                return int(match.group(1))
        return None
    except:
        return None

def generate_final_report():
    """Generate comprehensive interview report"""
    if not st.session_state.scores:
        return "No evaluations available yet."
    
    avg_score = sum(st.session_state.scores) / len(st.session_state.scores)
    
    report = f"""
    ## 📊 Interview Performance Report
    
    **Role:** {st.session_state.selected_role}
    **Date:** {datetime.now().strftime("%Y-%m-%d %H:%M")}
    **Questions Answered:** {len(st.session_state.scores)}
    **Average Score:** {avg_score:.1f}/10
    
    
    """
    
    if avg_score >= 8:
        report += "\n✅ **Excellent Performance!** You demonstrated strong understanding of the concepts."
    elif avg_score >= 6:
        report += "\n👍 **Good Performance!** You have a solid foundation with room for improvement."
    elif avg_score >= 4:
        report += "\n📚 **Needs Improvement.** Focus on strengthening your fundamentals."
    else:
        report += "\n⚠️ **Significant Gaps.** Consider reviewing core concepts thoroughly."
    
    report += f"\n\n### Detailed Breakdown:\n"
    for i, item in enumerate(st.session_state.conversation_history, 1):
        if 'question' in item and 'answer' in item:
            report += f"\n**Question {i}:** {item['question']}\n"
            report += f"**Your Answer:** {item['answer'][:200]}{'...' if len(item['answer']) > 200 else ''}\n"
            if i <= len(st.session_state.scores):
                report += f"**Score:** {st.session_state.scores[i-1]}/10\n\n"
    
    return report

# Main UI Header
st.markdown('<div class="main-header">🚀 AI Mock Interviewer</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Master Your Technical Interviews with AI-Powered Dynamic Questions</div>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚙️ Interview Settings")
    st.markdown("---")
    
    if not st.session_state.interview_started:
        selected_role = st.selectbox(
            "🎯 Select Your Target Role",
            list(ROLE_CONTEXTS.keys()),
            help="Choose the role you're interviewing for"
        )
        
        num_questions = st.slider(
            "📝 Number of Questions",
            min_value=3,
            max_value=15,
            value=8,
            help="How many questions do you want to answer?"
        )
        
        st.info(f"🤖 AI will generate **{num_questions}** unique questions tailored to your responses")
        
        st.markdown("---")
        
        if st.button("🚀 Start Interview", type="primary"):
            st.session_state.selected_role = selected_role
            st.session_state.max_questions = num_questions
            st.session_state.interview_started = True
            st.session_state.question_count = 0
            st.session_state.conversation_history = []
            st.session_state.scores = []
            st.session_state.waiting_for_answer = False
            
            with st.spinner("🤔 AI is crafting your first question..."):
                first_question = generate_next_question(selected_role, [], 0)
                st.session_state.current_question = first_question
                st.session_state.waiting_for_answer = True
            st.rerun()
    else:
        st.success(f"🎯 **Role:** {st.session_state.selected_role}")
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("✅ Answered", st.session_state.question_count)
        with col2:
            st.metric("📋 Remaining", st.session_state.max_questions - st.session_state.question_count)
        
        if st.session_state.scores:
            avg = sum(st.session_state.scores)/len(st.session_state.scores)
            st.metric("⭐ Avg Score", f"{avg:.1f}/10")
        
        st.markdown("---")
        
        if st.button("🏁 End & View Report"):
            st.session_state.show_report = True
            st.rerun()
        
        if st.button("🔄 Reset Interview"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    st.markdown("---")
    st.markdown("### 💡 Pro Tips")
    st.markdown("""
    • Be clear and detailed
    • Explain your reasoning
    • Use real examples
    • AI adapts to your level
    • Take your time
    """)

# Main content area
if not st.session_state.interview_started:
    # Welcome screen with 3 feature cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="welcome-card">
            <span class="feature-icon">🧠</span>
            <h3>Dynamic AI Questions</h3>
            <p>Every question is uniquely generated based on your previous answers. Experience a truly adaptive interview.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="welcome-card">
            <span class="feature-icon">📈</span>
            <h3>Intelligent Feedback</h3>
            <p>Get detailed evaluation on correctness, depth, and clarity. Learn exactly what to improve.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="welcome-card">
            <span class="feature-icon">🎯</span>
            <h3>Real Interview Feel</h3>
            <p>Natural conversation flow that mimics actual technical interviews. Build confidence!</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Info box
    st.markdown("""
    <div class="info-box">
        <h4>🚀 How It Works:</h4>
        <ol>
            <li><strong>Choose</strong> your target role and number of questions in the sidebar</li>
            <li><strong>Start</strong> the interview - AI generates your first question</li>
            <li><strong>Answer</strong> thoughtfully - AI analyzes your response in real-time</li>
            <li><strong>Learn</strong> from detailed feedback on each answer</li>
            <li><strong>Progress</strong> through dynamically generated follow-up questions</li>
            <li><strong>Review</strong> your complete performance report at the end</li>
        </ol>
        <p style="margin-top: 1rem;"><strong>✨ Powered by:</strong> Groq AI (Llama 3.3 70B) | Free Forever</p>
    </div>
    """, unsafe_allow_html=True)
    
elif 'show_report' in st.session_state and st.session_state.show_report:
    # Final report in glass card
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.markdown(generate_final_report())
    st.markdown('</div>', unsafe_allow_html=True)
    
    if st.button("📥 Download Report"):
        report_text = generate_final_report()
        st.download_button(
            label="Download as Text File",
            data=report_text,
            file_name=f"interview_report_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
            mime="text/plain"
        )
    
else:
    # Interview in progress
    if st.session_state.question_count < st.session_state.max_questions:
        # Progress bar
        progress = st.session_state.question_count / st.session_state.max_questions
        st.progress(progress)
        st.markdown(f'<p class="caption">Question {st.session_state.question_count + 1} of {st.session_state.max_questions}</p>', unsafe_allow_html=True)
        
        # Display current question
        if st.session_state.current_question:
            st.markdown(f'''
            <div class="question-box">
                <h3>❓ Question {st.session_state.question_count + 1}</h3>
                <p>{st.session_state.current_question}</p>
            </div>
            ''', unsafe_allow_html=True)
        
        # Answer input
        user_answer = st.text_area(
            "💭 Your Answer:",
            height=200,
            placeholder="Share your thoughts here... The AI will analyze your response and generate the next question accordingly.",
            key=f"answer_{st.session_state.question_count}"
        )
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            if st.button("✅ Submit Answer", type="primary", disabled=not user_answer.strip()):
                if user_answer.strip():
                    with st.spinner("🤔 AI is evaluating your answer..."):
                        feedback = evaluate_answer(st.session_state.current_question, user_answer)
                        score = extract_score(feedback)
                        
                        st.session_state.conversation_history.append({
                            'question': st.session_state.current_question,
                            'answer': user_answer,
                            'feedback': feedback
                        })
                        
                        if score:
                            st.session_state.scores.append(score)
                        
                        st.markdown(f'<div class="feedback-box"><h3>📝 AI Feedback</h3><div>{feedback}</div></div>', unsafe_allow_html=True)
                        
                        st.session_state.question_count += 1
                        
                        if st.session_state.question_count < st.session_state.max_questions:
                            with st.spinner("🎯 Generating your next question..."):
                                next_question = generate_next_question(
                                    st.session_state.selected_role,
                                    st.session_state.conversation_history,
                                    st.session_state.question_count
                                )
                                st.session_state.current_question = next_question
                            
                            if st.button("➡️ Next Question"):
                                st.rerun()
                        else:
                            st.balloons()
                            st.success("🎉 Interview Complete! Click 'End & View Report' in the sidebar.")
        
        with col2:
            if st.button("⏭️ Skip"):
                st.session_state.question_count += 1
                if st.session_state.question_count < st.session_state.max_questions:
                    with st.spinner("Generating next question..."):
                        next_question = generate_next_question(
                            st.session_state.selected_role,
                            st.session_state.conversation_history,
                            st.session_state.question_count
                        )
                        st.session_state.current_question = next_question
                st.rerun()
        
        # Previous Q&A
        if st.session_state.conversation_history:
            with st.expander("📜 View Previous Questions & Feedback"):
                for i, item in enumerate(st.session_state.conversation_history, 1):
                    st.markdown(f"**Q{i}:** {item['question']}")
                    st.markdown(f"**Your Answer:** {item['answer']}")
                    st.markdown(f"**Feedback:** {item['feedback']}")
                    st.divider()
    
    else:
        st.balloons()
        st.success("🎉 Congratulations! You've completed the interview!")
        st.info("Click 'End & View Report' in the sidebar to see your detailed performance analysis.")

# Footer
st.markdown("""
<div class="footer">
    <p>Built with ❤️ using <strong>Streamlit</strong> & <strong>Groq AI</strong></p>
    <p>Powered by Llama 3.3 70B • Dynamic Questions • Real-time Feedback</p>
    <p>Created by <strong>Soni</strong> | <a href="https://github.com/yourusername/ai-mock-interviewer" target="_blank">GitHub</a> | <a href="https://linkedin.com/in/yourprofile" target="_blank">LinkedIn</a></p>
</div>
""", unsafe_allow_html=True)