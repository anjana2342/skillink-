from django.db import models

from accounts.models import User
from skills.models import Skill

class Barter(models.Model):
    giver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='barter_giver')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='barter_receiver')
    skill_offered = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='skill_offered')
    skill_received = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='skill_received', blank=True, null=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.giver.full_name} ↔ {self.receiver.full_name}"