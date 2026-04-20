from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.agent_service import generate_answer
from .repositories.supabase_repo import save_chat


@api_view(['POST'])
def chat_api(request):
    question = request.data.get("question")

    answer = generate_answer(question)

    # 👇 Calls repository
    save_chat(question, answer)

    return Response({
        "answer": answer
    })
