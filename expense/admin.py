from django.contrib import admin
from .models import UserProfileModel,ExpenseModel
# Register your models here.


class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('name','you_give','you_get','description')
    
admin.site.register(UserProfileModel)
admin.site.register(ExpenseModel,ExpenseAdmin)