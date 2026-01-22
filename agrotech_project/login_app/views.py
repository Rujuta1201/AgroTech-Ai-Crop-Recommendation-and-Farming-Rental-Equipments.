from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

def login_view(request):
    """
    Handles user login. If the user is already authenticated, 
    they are redirected to the dashboard immediately.
    """
    # 1. Check if user is already logged in
    if request.user.is_authenticated:
        return redirect('dashboard_home')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            # 2. Establish the session
            login(request, user)
            
            # 3. Redirect to dashboard (or the page they tried to access)
            return redirect('dashboard_home')
    else:
        form = AuthenticationForm()
    
    return render(request, 'login.html', {'form': form})

def register_view(request):
    """
    Handles new user registration and logs them in automatically after success.
    """
    if request.user.is_authenticated:
        return redirect('dashboard_home')

    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Log in the user immediately after signing up
            return redirect('dashboard_home')
    else:
        form = UserCreationForm()
        
    return render(request, 'register.html', {'form': form})

def logout_view(request):
    """
    Logs out the user and sends them back to the login screen.
    """
    logout(request)
    return redirect('login')