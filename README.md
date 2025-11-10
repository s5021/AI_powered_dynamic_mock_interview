# 🎯 AI Mock Interviewer

An AI-powered technical interview practice platform that provides real-time feedback on your answers.

## Features
- 🎓 Multiple role-specific question sets (ML Engineer, Data Scientist, NLP Engineer, etc.)
- 🤖 AI-powered answer evaluation using Groq's Llama 3.1 70B model
- 📊 Detailed performance reports with scoring
- 💡 Constructive feedback on each answer
- 📈 Progress tracking throughout the interview

## Tech Stack
- **Frontend:** Streamlit
- **AI Model:** Groq API (Llama 3.1 70B)
- **Language:** Python 3.8+

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/ai-mock-interviewer.git
cd ai-mock-interviewer
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file and add your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

5. Run the app:
```bash
streamlit run app.py
```

## Get Your Free Groq API Key
1. Visit https://console.groq.com/
2. Sign up (free)
3. Go to API Keys section
4. Create new API key
5. Copy and paste in `.env` file

## Usage
1. Select your target role
2. Click "Start Interview"
3. Answer questions thoughtfully
4. Review AI feedback
5. Get your performance report

## Demo
https://s5021-ai-powered-dynamic-mock-interview-app-9mvish.streamlit.app/

## Author
**Soni**
- LinkedIn: https://www.linkedin.com/in/soni-72780a2a6/

