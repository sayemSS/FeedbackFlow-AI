from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from database import SessionLocal
from models import Feedback, Analysis
from analyzer import analyze_feedback

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # যেকোনো origin থেকে access
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ⭐ Static files serve করুন
app.mount("/static", StaticFiles(directory="static"), name="static")

# Request model
class FeedbackInput(BaseModel):
    user_name: str
    feedback_text: str

# 1️⃣ Submit Feedback (Fixed version)
@app.post("/submit-feedback")
def submit_feedback(feedback: FeedbackInput):
    db = SessionLocal()
    
    try:
        # Step 1: Save feedback
        new_feedback = Feedback(
            user_name=feedback.user_name,
            feedback_text=feedback.feedback_text
        )
        db.add(new_feedback)
        db.commit()
        db.refresh(new_feedback)
        
        # 👉 এখানেই id capture করে নিন (db close করার আগে!)
        feedback_id = new_feedback.id
        feedback_text = new_feedback.feedback_text
        
        # Step 2: Analyze feedback
        result = analyze_feedback(feedback_text)
        
        # Step 3: Save analysis
        new_analysis = Analysis(
            feedback_id=feedback_id,
            sentiment=result["sentiment"],
            keywords=result["keywords"]
        )
        db.add(new_analysis)
        db.commit()
        
        # Response তৈরি করুন (db close করার আগে!)
        response = {
            "message": "Feedback submitted successfully",
            "feedback_id": feedback_id,
            "sentiment": result["sentiment"]
        }
        
        return response
        
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    
    finally:
        db.close()

# 2️⃣ Get All Feedbacks
@app.get("/feedbacks")
def get_feedbacks():
    db = SessionLocal()
    try:
        feedbacks = db.query(Feedback).all()
        # Convert to dict before closing session
        result = [
            {
                "id": f.id,
                "user_name": f.user_name,
                "feedback_text": f.feedback_text,
                "created_at": str(f.created_at)
            }
            for f in feedbacks
        ]
        return result
    finally:
        db.close()

# 3️⃣ Get Analysis Results
@app.get("/analysis")
def get_analysis():
    db = SessionLocal()
    try:
        results = db.query(Analysis).all()
        # Convert to dict before closing session
        result = [
            {
                "id": a.id,
                "feedback_id": a.feedback_id,
                "sentiment": a.sentiment,
                "keywords": a.keywords,
                "analyzed_at": str(a.analyzed_at)
            }
            for a in results
        ]
        return result
    finally:
        db.close()