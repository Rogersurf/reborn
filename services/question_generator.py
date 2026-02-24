# services/question_generator.py

import json
import re
from huggingface_hub import InferenceClient
from core.settings import settings
from domain.question import Question


class QuestionGenerator:
    """
    Generates structured multiple-choice questions from text chunks
    using HuggingFace Inference API.

    Includes robust JSON sanitization and normalization to handle
    imperfect LLM outputs.
    """

    def __init__(self):
        self.client = InferenceClient(
            model=settings.LLM_MODEL,
            token=settings.HF_TOKEN
        )

    def generate(self, text_chunk: str) -> Question:
        """
        Generate one multiple-choice question from a text chunk.
        """

        response = self.client.chat_completion(
            messages=[
                {
                    "role": "system",
                    "content": "You generate valid JSON only."
                },
                {
                    "role": "user",
                    "content": f"""
Generate ONE multiple choice question from the text below.

{text_chunk}

Return ONLY valid JSON in this format:

{{
  "question": "...",
  "options": ["option 1", "option 2", "option 3", "option 4"],
  "correct_index": 0,
  "explanation": "..."
}}

Do not include markdown.
Do not include commentary.
Do not include extra text.
"""
                }
            ],
            max_tokens=500,
            temperature=0.7
        )

        raw_output = response.choices[0].message.content

        if not raw_output:
            raise ValueError("Empty response from LLM")

        # -----------------------------
        # CLEAN RAW OUTPUT
        # -----------------------------
        cleaned = raw_output.strip()

        # Remove markdown blocks if present
        if cleaned.startswith("```"):
            parts = cleaned.split("```")
            if len(parts) >= 2:
                cleaned = parts[1]

        # Extract JSON block
        start = cleaned.find("{")
        end = cleaned.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(f"No JSON found in:\n{cleaned}")

        cleaned = cleaned[start:end + 1]

        # Remove invalid control characters
        cleaned = re.sub(r"[\x00-\x1f\x7f]", "", cleaned)

        # Replace line breaks to prevent JSON corruption
        cleaned = cleaned.replace("\n", " ").replace("\r", "")

        # Fix broken patterns like: "option A": "text"
        cleaned = re.sub(r'"option [A-D]":', '"', cleaned)

        # -----------------------------
        # PARSE JSON
        # -----------------------------
        try:
            data = json.loads(cleaned)
        except json.JSONDecodeError as e:
            raise ValueError(
                f"Invalid JSON received:\n{cleaned}\nError: {e}"
            )

        # -----------------------------
        # NORMALIZE OPTIONS
        # -----------------------------
        options = data.get("options")

        # If options came as dict → convert to list
        if isinstance(options, dict):
            options = list(options.values())

        if not isinstance(options, list):
            raise ValueError("Options field is not a list")

        # Clean prefixes like "option A: ..."
        normalized_options = []
        for opt in options:
            if isinstance(opt, str):
                opt = re.sub(
                    r"option [A-D]:\s*",
                    "",
                    opt,
                    flags=re.IGNORECASE
                )
                normalized_options.append(opt.strip())

        # Validate minimum structure
        if "question" not in data or "correct_index" not in data:
            raise ValueError("Missing required JSON fields")

        return Question(
            statement=data["question"].strip(),
            options=normalized_options,
            correct_answer=str(data["correct_index"]),
            explanation=data.get("explanation", "").strip()
        )