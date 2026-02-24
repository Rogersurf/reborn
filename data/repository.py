# data/repository.py

import json
from domain.question import Question
from data.database import Database

class QuestionRepository:

    def __init__(self):
        self.db = Database()

    def save(self, question: Question):
        cursor = self.db.conn.cursor()
        qid = question.generate_id()

        import json

        cursor.execute("""
            INSERT INTO questions VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            qid,
            str(question.statement),
            json.dumps(question.options),
            str(question.correct_answer),
            json.dumps(question.explanation),  # 🔥 força string
            str(question.topic),
            int(question.difficulty)
        ))

        self.db.conn.commit()

    def get_random(self):
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT 1")
        row = cursor.fetchone()

        if not row:
            return None

        return Question(
            statement=row[1],
            options=json.loads(row[2]),
            correct_answer=row[3],
            explanation=json.loads(row[4]) if row[4].startswith("{") else row[4])