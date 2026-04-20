from core.database import supabase
from datetime import datetime


def save_chat(question, answer):
    data = {
        "created_at": datetime.now().isoformat(),
        "question": question,
        "answer": answer
    }

    # 🔥 THIS LINE GOES HERE
    supabase.table("chat_history").insert(data).execute()
