from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import SessionLocal
from models import Feedback, Analysis
from analyzer import analyze_feedback

app = FastAPI()

# Request model
class FeedbackInput(BaseModel):
    user_name: str
    feedback_text: str

# 1️⃣ Submit Feedback (User → Database)
@app.post("/submit-feedback")
def submit_feedback(feedback: FeedbackInput):
    db = SessionLocal()
    
    # Step 1: Save feedback
    new_feedback = Feedback(
        user_name=feedback.user_name,
        feedback_text=feedback.feedback_text
    )
    db.add(new_feedback)
    db.commit()
    db.refresh(new_feedback)
    
    # Step 2: Analyze feedback
    result = analyze_feedback(feedback.feedback_text)
    
    # Step 3: Save analysis
    new_analysis = Analysis(
        feedback_id=new_feedback.id,
        sentiment=result["sentiment"],
        keywords=result["keywords"]
    )
    db.add(new_analysis)
    db.commit()
    
    db.close()
    
    return {
        "message": "Feedback submitted successfully",
        "feedback_id": new_feedback.id,
        "sentiment": result["sentiment"]
    }

# 2️⃣ Get All Feedbacks (Admin View)
@app.get("/feedbacks")
def get_feedbacks():
    db = SessionLocal()
    feedbacks = db.query(Feedback).all()
    db.close()
    return feedbacks

# 3️⃣ Get Analysis Results
@app.get("/analysis")
def get_analysis():
    db = SessionLocal()
    results = db.query(Analysis).all()
    db.close()
    return results