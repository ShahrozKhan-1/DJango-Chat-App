from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class FriendRequest(models.Model):
    sender = models.ForeignKey(User, related_name="sent_request", on_delete=models.CASCADE)
    reciever = models.ForeignKey(User, related_name="recieve_request", on_delete=models.CASCADE)
    accepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sender} + {self.reciever}"