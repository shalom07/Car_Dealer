from .models import UserMessage

def unread_messages_count(request):
    if request.user.is_authenticated:
        return {
            "unread_messages_count": UserMessage.objects.filter(
                recipient=request.user, is_read=False
            ).count()
        }
    return {"unread_messages_count": 0}
