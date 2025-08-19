from django.contrib import admin
from .models import Profile
# Register your models here.

class userProfile(admin.ModelAdmin):
    list_display = ('user', 'gender', 'age',)