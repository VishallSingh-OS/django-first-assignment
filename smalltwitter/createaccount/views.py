
from django.shortcuts import render, redirect
from .forms import UserRegisterForm, ProfileUpdateForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = ProfileUpdateForm(request.POST, request.FILES) 

        if user_form.is_valid() and profile_form.is_valid():
            
            user = user_form.save(commit=False)
            user.username = user_form.cleaned_data['email'] 
            user.set_password(user_form.cleaned_data['password']) 
            user.save()

            
            profile = profile_form.save(commit=False)
            profile.user = user 
            
            
            hobbies = profile_form.cleaned_data.get('hobbies')
            profile.hobbies = ', '.join(hobbies) 
            
            profile.save()

            messages.success(request, 'Your account has been created! You are now able to log in.')
            return redirect('home') 
    else:
        user_form = UserRegisterForm()
        profile_form = ProfileUpdateForm()

    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'createaccount/register.html', context)