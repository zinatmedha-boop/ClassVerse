
from collections import Counter

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from backend.app.experiments.run_simulation import run_simulation
from backend.app.analysis.sentiment import load_sentiment_model
from backend.app.analysis.preprocessing import preprocess_text
from backend.app.analysis.relevance import analyze_relevance
from backend.app.analysis.repetition import analyze_repetition


# Initialize FastAPI
app = FastAPI(
    title="ClassVerse API",
    description="Backend API for the ClassVerse multi-agent simulation.",
    version="1.0.0"
)


# Allow our React frontend to communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:3000"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define the incoming simulation request
class SimulationRequest(BaseModel):
    topic: str = Field(
        min_length=1,
        max_length=200
    )

    rounds: int = Field(
        default=2,
        ge=1,
        le=10
    )


# Load the sentiment model only when first needed
_sentiment_artifact = None


def get_sentiment_artifact():
    global _sentiment_artifact

    if _sentiment_artifact is None:
        _sentiment_artifact = load_sentiment_model()

    return _sentiment_artifact


# Basic API health check
@app.get("/")
def home():
    return {
        "message": "Welcome to ClassVerse API!",
        "status": "running"
    }


# Start a new conversation simulation
@app.post("/api/simulations")
def create_simulation(request: SimulationRequest):
    try:
        conversation = run_simulation(
            topic=request.topic,
            rounds=request.rounds
        )

        return conversation

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# Run all three NLP analyses on a completed conversation
@app.post("/api/analysis")
def analyze_conversation(conversation: dict):

    messages = conversation.get("messages", [])

    if not isinstance(messages, list) or not messages:
        raise HTTPException(
            status_code=400,
            detail="Conversation has no messages."
        )

    if not all(
        isinstance(message, dict)
        and isinstance(message.get("text"), str)
        for message in messages
    ):
        raise HTTPException(
            status_code=400,
            detail="Every message must contain text."
        )

    try:
        # -------------------------
        # 1. Sentiment Analysis
        # -------------------------

        artifact = get_sentiment_artifact()
        model = artifact["model"]

        sentiment_results = []

        for message in messages:
            original_text = message["text"]

            # Apply the same preprocessing used during training
            cleaned_text = preprocess_text(original_text)

            prediction = model.predict([cleaned_text])[0]
            probabilities = model.predict_proba([cleaned_text])[0]

            # Use the classifier's actual class order
            class_labels = model.classes_

            probability_dict = {
                str(label): round(float(probability), 4)
                for label, probability in zip(
                    class_labels,
                    probabilities
                )
            }

            confidence = max(probability_dict.values())

            sentiment_results.append({
                "message_id": message.get("message_id"),
                "agent_id": message.get("agent_id"),
                "agent_name": message.get("agent_name"),
                "text": original_text,
                "sentiment": str(prediction),
                "confidence": round(confidence, 4),
                "probabilities": probability_dict
            })

        sentiment_counts = Counter(
            result["sentiment"]
            for result in sentiment_results
        )

        sentiment_summary = {
            label: sentiment_counts.get(label, 0)
            for label in artifact["labels"]
        }

        sentiment_analysis = {
            "message_count": len(sentiment_results),
            "summary": sentiment_summary,
            "results": sentiment_results
        }

        # -------------------------
        # 2. Relevance Analysis
        # -------------------------

        relevance_analysis = analyze_relevance(conversation)

        # -------------------------
        # 3. Repetition Analysis
        # -------------------------

        repetition_analysis = analyze_repetition(conversation)

        # -------------------------
        # Combined Response
        # -------------------------

        return {
            "conversation_id": conversation.get("conversation_id"),
            "topic": conversation.get("topic"),
            "message_count": len(messages),
            "sentiment": sentiment_analysis,
            "relevance": relevance_analysis,
            "repetition": repetition_analysis
        }

    except FileNotFoundError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
