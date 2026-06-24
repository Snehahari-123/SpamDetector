
from django.shortcuts import render, redirect
from .models import MessageHistory

def home(request):

    result = ""

    if request.method == "POST":

        message = request.POST.get("message", "").lower()

        spam_words = [
            "win",
            "prize",
            "lottery",
            "click",
            "free",
            "offer"
        ]

        spam_count = sum(
            word in message
            for word in spam_words
        )

        percentage = (spam_count / len(spam_words)) * 100

        if spam_count > 0:
            result = f"🚫 Spam Message ({percentage:.0f}%)"
        else:
            result = "✅ Not Spam"

        MessageHistory.objects.create(
            message=message,
            result=result
        )

    history = MessageHistory.objects.all().order_by('-id')
    total_messages = MessageHistory.objects.count()

    spam_messages = MessageHistory.objects.filter(
      result__contains="Spam"
   ).count()

    not_spam_messages = total_messages - spam_messages
    return render(request, "index.html", {
    "result": result,
    "history": history,
    "total_messages": total_messages,
    "spam_messages": spam_messages,
    "not_spam_messages": not_spam_messages,
})
def clear_history(request):
    MessageHistory.objects.all().delete()
    return redirect('home')