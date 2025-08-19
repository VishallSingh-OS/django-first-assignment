from django.http import HttpResponse

def  home(request):
    return HttpResponse("<h1> this is the home page </h1>")

def about(request):
    return HttpResponse("<h1>Welcome to  Project: About page</h1>")
