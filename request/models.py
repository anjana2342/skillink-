from django.db import models

from accounts.models import User
from skills.models import Skill

class SkillRequest(models.Model):
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests_made')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[
        ('Pending', 'Pending'),
        ('Accepted', 'Accepted'),
        ('Declined', 'Declined'),
        ('Completed', 'Completed'),
    ], default='Pending')

    def __str__(self):
        return f"{self.requester.full_name} → {self.skill.title} ({self.status})"