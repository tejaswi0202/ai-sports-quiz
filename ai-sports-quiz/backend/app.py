from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI(title="AI Sports Quiz Generator")

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Change to ["http://localhost:5173"] in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------
# Request Model
# -------------------------------

class QuizRequest(BaseModel):
    sport: str
    difficulty: str


# -------------------------------
# Sample Quiz Data
# -------------------------------

quiz_data = {
    "Cricket": [
        {
            "question": "Who won the ICC Cricket World Cup 2011?",
            "options": {
                "A": "Australia",
                "B": "India",
                "C": "England",
                "D": "Pakistan"
            },
            "answer": "B. India",
            "explanation": "India defeated Sri Lanka in the final."
        },
        {
            "question": "Who is called the Master Blaster?",
            "options": {
                "A": "Virat Kohli",
                "B": "Rohit Sharma",
                "C": "Sachin Tendulkar",
                "D": "MS Dhoni"
            },
            "answer": "C. Sachin Tendulkar",
            "explanation": "Sachin Tendulkar is popularly known as the Master Blaster."
        },
        {
            "question": "How many players are there in a cricket team?",
            "options": {
                "A": "10",
                "B": "11",
                "C": "12",
                "D": "9"
            },
            "answer": "B. 11",
            "explanation": "Each cricket team has 11 players."
        }
    ],

    "Football": [
        {
            "question": "Which country won FIFA World Cup 2022?",
            "options": {
                "A": "France",
                "B": "Argentina",
                "C": "Brazil",
                "D": "Germany"
            },
            "answer": "B. Argentina",
            "explanation": "Argentina defeated France in the final."
        },
        {
            "question": "Who is known as CR7?",
            "options": {
                "A": "Messi",
                "B": "Neymar",
                "C": "Cristiano Ronaldo",
                "D": "Mbappe"
            },
            "answer": "C. Cristiano Ronaldo",
            "explanation": "Cristiano Ronaldo is popularly known as CR7."
        }
    ],

    "Badminton": [
        {
            "question": "Who won the Thomas Cup in 2022?",
            "options": {
                "A": "China",
                "B": "India",
                "C": "Indonesia",
                "D": "Japan"
            },
            "answer": "B. India",
            "explanation": "India won its first Thomas Cup in 2022."
        }
    ]
}


# -------------------------------
# Root API
# -------------------------------

@app.get("/")
def home():
    return {
        "message": "AI Sports Quiz Generator Backend Running"
    }


# -------------------------------
# Generate Quiz
# -------------------------------

@app.post("/generate")
def generate_quiz(request: QuizRequest):

    sport = request.sport

    questions = quiz_data.get(sport, [])

    random.shuffle(questions)

    return {
        "sport": request.sport,
        "difficulty": request.difficulty,
        "questions": questions[:5]
    }


# -------------------------------
# Regenerate Quiz
# -------------------------------

@app.post("/regenerate")
def regenerate_quiz(request: QuizRequest):

    sport = request.sport

    questions = quiz_data.get(sport, [])

    random.shuffle(questions)

    return {
        "sport": request.sport,
        "difficulty": request.difficulty,
        "questions": questions[:5]
    }