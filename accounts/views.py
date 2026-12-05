from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login
from django.contrib import messages
from .forms import LoginForm


# Create your views here.
class LoginView(View):
    login_template = 'login.html'

    def get(self, request):
        return render(request, self.login_template, context={
            'form': LoginForm()
        })
    def post(self, request):
        username = request.POST.get('username')
        password = request.POST.get('password')

        print(f"authentication started, username: {username}, password: {password}")
        user = authenticate(request, username=username, password=password)

        print(f"authentication result: {user}")

        if user:
            login(request, user)
            print(f"user logged in")
            return redirect('home')

        print(f"user not logged in, invalid credentials")

        messages.error(request, 'Invalid username or password.')
        return render(request, self.login_template, context={
            'form': LoginForm(),
            'error_text': 'Invalid username or password.'
        })

