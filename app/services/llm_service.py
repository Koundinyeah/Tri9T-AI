import google.generativeai as genai
import json
import re
from app.core.config import settings

class LLMService:
    def __init__(self):
        if settings.LLM_API_KEY:
            genai.configure(api_key=settings.LLM_API_KEY)
        # Using a reliable model, gemini-1.5-pro or flash depending on availability
        self.model = genai.GenerativeModel('gemini-pro')

    def generate_qa(self, context: str, retries: int = 3) -> list:
        prompt = f"""
        Given the following context from a document, generate 3 high-quality question-and-answer test cases.
        You MUST output ONLY valid JSON in the exact structure shown below, with no markdown formatting or extra text.
        
        [
            {{
                "question": "What is ...?",
                "answer": "The answer is ..."
            }}
        ]
        
        Context:
        {context}
        """
        
        for attempt in range(retries):
            try:
                response = self.model.generate_content(prompt)
                text = response.text
                
                if text.startswith("```json"):
                    text = text[7:]
                if text.startswith("```"):
                    text = text[3:]
                if text.endswith("```"):
                    text = text[:-3]
                    
                text = text.strip()
                
                qa_list = json.loads(text)
                
                for qa in qa_list:
                    if "question" not in qa or "answer" not in qa:
                        raise ValueError("Invalid schema")
                
                return qa_list
                
            except Exception as e:
                if attempt == retries - 1:
                    raise RuntimeError(f"Failed to generate valid QA after {retries} attempts: {str(e)}")
                    
        return []
