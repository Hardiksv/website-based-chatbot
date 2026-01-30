def init_memory(session_state, max_turns=4):
    if "chat_history" not in session_state:
        session_state.chat_history = []
    session_state.max_turns = max_turns


def add_to_memory(session_state, question, answer):
    session_state.chat_history.append(
        {"question": question, "answer": answer}
    )
    # keep only last N turns
    session_state.chat_history = session_state.chat_history[-session_state.max_turns:]


def get_memory_context(session_state):
    if "chat_history" not in session_state:
        return ""

    memory_text = ""
    for turn in session_state.chat_history:
        memory_text += f"Q: {turn['question']}\nA: {turn['answer']}\n\n"

    return memory_text.strip()
