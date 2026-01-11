from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.urls import reverse

from login_app.forms import UserForm, UserInfoForm
from login_app.models import UserInfo
from django.contrib.auth.models import User


def index(request):
    """
    Home page view. Shows user info if authenticated.
    """
    context = {}

    if request.user.is_authenticated:
        user = request.user
        context['user_basic_info'] = user

        try:
            user_info = UserInfo.objects.get(user=user)
            context['user_more_info'] = user_info
        except UserInfo.DoesNotExist:
            # Handle case where UserInfo doesn't exist (e.g., after registration)
            context['user_more_info'] = None

    return render(request, 'login_app/index.html', context)


def register(request):
    """
    User registration view.
    """
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        user_info_form = UserInfoForm(request.POST, request.FILES)

        if user_form.is_valid() and user_info_form.is_valid():
            # Save user
            user = user_form.save()
            user.set_password(user.password)
            user.save()

            # Save user info
            user_info = user_info_form.save(commit=False)
            user_info.user = user
            user_info.save()

            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login_app:login')
    else:
        user_form = UserForm()
        user_info_form = UserInfoForm()

    return render(request, 'login_app/register.html', {
        'user_form': user_form,
        'user_info_form': user_info_form,
    })


def login_page(request):
    """
    Login page view.
    """
    return render(request, 'login_app/login.html')


def user_login(request):
    """
    Handle user login.
    """
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('login_app:index')
        else:
            messages.error(request, 'Invalid login credentials.')
            return redirect('login_app:login')
    else:
        return redirect('login_app:login')


@login_required
def user_logout(request):
    """
    Handle user logout.
    """
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login_app:index')
