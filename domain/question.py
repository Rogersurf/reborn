# domain/question.py

from dataclasses import dataclass
from typing import List
import uuid

@dataclass
class Question:
    statement: str
    options: List[str]
    correct_answer: str
    explanation: str
    topic: str = "Deep Learning"
    difficulty: int = 3

    def generate_id(self) -> str:
        return str(uuid.uuid4())