from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

import os
port = int(os.environ.get("PORT", 10000))

app = FastAPI()

# Request schema
class InputText(BaseModel):
    text: str

# Response schema
class AnalysisResponse(BaseModel):
    pros: List[str]
    cons: List[str]
    overall: str

@app.post("/analyze", response_model=AnalysisResponse)
def analyze_text(data: InputText):
    
    text = data.text

    # --- Dummy logic ---
    pros = [
        f"Positive aspect of: {text}",
        "Good usability",
        "Efficient design"
    ]
    
    cons = [
        f"Negative aspect of: {text}",
        "Limited scalability",
        "Potential edge cases"
    ]
    
    overall = f"Overall, the input '{text}' has mixed qualities."

    return {
        "pros": pros,
        "cons": cons,
        "overall": overall
    }