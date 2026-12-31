from django.db import models
from django.contrib.auth import get_user_model
from datetime import datetime,date
from django.utils import timezone
from django.core.validators import MinValueValidator
# Create your models here.



class UserProfileModel(models.Model):
    user = models.OneToOneField(get_user_model(),on_delete=models.CASCADE,related_name="UserProfileModel_user",null=True,blank=True)
    income = models.FloatField(null=True)
    balance = models.FloatField(null=True,blank=True)
    expenses = models.FloatField(null=True,blank=True)

    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True,editable=False)

    def __str__(self):
        return self.user.username

    
class ExpenseModel(models.Model):
    user = models.ForeignKey(get_user_model(),on_delete=models.CASCADE,related_name="ExpenseModel_user")
    date = models.DateField(default=date.today)
    name = models.CharField(max_length=50)
    you_give = models.FloatField(null=True,blank=True,validators=[MinValueValidator(0.0)])
    you_get = models.FloatField(null=True,blank=True,validators=[MinValueValidator(0.0)])
    description = models.TextField(null=True,blank=True,validators=[MinValueValidator(0.0)])
    
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True,editable=False)

    def __str__(self):
        return f'name={self.name},desc={self.description}'