from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import CustomerRegistrationForm


def register(request):
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists.")
                return render(request, 'register.html', {'form': form})

            user = User.objects.create_user(
                username=username,
                email=form.cleaned_data['email'],
                password=password
            )

            customer = form.save(commit=False)
            customer.user = user
            customer.save()

            messages.success(request, "Registration successful! Please login.")
            return redirect('login')

    else:
        form = CustomerRegistrationForm()

    return render(request, 'register.html', {'form': form})


def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if user.is_superuser:
                messages.error(request, "Admin accounts cannot use customer login.")
            else:
                login(request, user)
                messages.success(request, "Welcome to LongDriveGo!")
                return redirect('login')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'login.html')


def user_logout(request):
    logout(request)
    return redirect('login')