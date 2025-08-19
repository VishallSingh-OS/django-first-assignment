
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    
    GENDER_CHOICES = (('Male', 'Male'), ('Female', 'Female'))
    INCOME_SOURCES = (
        ('Employed', 'Employed'),
        ('Business', 'Business'),
        ('Student', 'Student'),
        ('Other', 'Other'),
    )

    gender = models.CharField(max_length=6, choices=GENDER_CHOICES)
    hobbies = models.CharField(max_length=200, blank=True) 
    source_of_income = models.CharField(max_length=20, choices=INCOME_SOURCES)
    income = models.PositiveIntegerField(default=20000)
    profile_picture = models.ImageField(default='default.jpg', upload_to='profile_pics')
    age = models.PositiveIntegerField(null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return f'{self.user.username} Profile'