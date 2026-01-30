import re
from typing import List, Dict
from langchain_community.chat_models import ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage


SYSTEM_PROMPT = """
You are a website-based assistant.

Rules:
- Answer questions using ONLY the provided website content.
- Do NOT use any external knowledge.
- Do NOT make up answers.

If the answer is not explicitly present in the website content,
respond EXACTLY with:
"The answer is not available on the provided website."
"""


class QAChain:
    def __init__(self):
        self.llm = ChatOllama(
            model="phi",
            temperature=0
        )

    def _keywords(self, text: str):
        text = text.lower()
        text = re.sub(r"[^a-z0-9\s]", "", text)
        words = text.split()
        stopwords = {
            "the", "is", "a", "an", "and", "or", "to", "of", "in", "for",
            "with", "on", "as", "by", "that", "it", "this", "are", "be"
        }
        return {w for w in words if w not in stopwords and len(w) > 3}

    def answer(self, question: str, contexts: List[Dict], memory: str = "") -> str:
        if not contexts:
            return "The answer is not available on the provided website."

        context_text = "\n\n".join(ctx["text"] for ctx in contexts)

        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(
                content=f"""
Previous Conversation Context:
{memory}

Website Content:
{context_text}

Question:
{question}
"""
            )
        ]

        response = self.llm.invoke(messages)
        answer = response.content.strip()

        # 🔒 KEYWORD OVERLAP GROUNDING
        answer_keys = self._keywords(answer)
        context_keys = self._keywords(context_text)

        if not answer_keys:
            return "The answer is not available on the provided website."

        overlap_ratio = len(answer_keys & context_keys) / len(answer_keys)

        # Require at least 60% grounding
        if overlap_ratio < 0.6:
            return "The answer is not available on the provided website."

        return answer
