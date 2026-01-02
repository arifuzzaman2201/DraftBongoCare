import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

def chat_page(request):
    return render(request, "chat_app/chat.html")

@csrf_exempt
def chat_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        msg = data.get("message","").lower()

        if "sad" in msg or "depress" in msg:
            reply = "I'm really sorry you're feeling this way 💙. Do you want to talk about what happened?"
        elif "stress" in msg or "anxious" in msg:
            reply = "That sounds stressful 😔. Want to share what's causing this?"
        elif "hi" in msg or "hello" in msg:
            reply = "Hello 😊 I'm here for you. How are you feeling today?"
        else:
            reply = "Thank you for sharing. Tell me a little more."

        return JsonResponse({"reply": reply})
