
from django import forms
from django.contrib.auth.models import User
from .models import Profile

class UserRegisterForm(forms.ModelForm):
    
    password = forms.CharField(widget=forms.PasswordInput)
    confirm_password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password']

    
    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match!")
        return confirm_password


class ProfileUpdateForm(forms.ModelForm):
    
    HOBBY_CHOICES = (
        ('Music', 'Music'),
        ('Sports', 'Sports'),
        ('Travel', 'Travel'),
        ('Movies', 'Movies'),
    )
    hobbies = forms.MultipleChoiceField(
        choices=HOBBY_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Profile
        fields = [
            'gender', 'hobbies', 'source_of_income', 'income',
            'profile_picture', 'age', 'bio'
        ]
        widgets = {
            'gender': forms.RadioSelect, 
        }