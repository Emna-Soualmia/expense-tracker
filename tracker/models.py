from django.db import models
from django.contrib.auth.models import User

user = models.ForeignKey(User, on_delete=models.CASCADE)

class Expense(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=50)
    description = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.category} - {self.amount}"