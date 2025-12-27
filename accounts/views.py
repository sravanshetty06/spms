from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import RegisterForm
from .decorators import role_required



# -----------------------
# AUTH VIEWS
# -----------------------

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


# -----------------------
# ROLE-BASED DASHBOARD
# -----------------------

@login_required
def dashboard(request):
    role = request.user.userprofile.role

    if role == 'admin':
        return render(request, 'accounts/admin_dashboard.html')
    return render(request, 'accounts/user_dashboard.html')


# -----------------------
# HOME REDIRECT
# -----------------------

def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')
# -----------------------
# PERMISSION PROTECTED VIEWS
# -----------------------

@login_required
@role_required('admin')
def admin_only_view(request):
    return render(request, 'accounts/admin_only.html')


@login_required
@role_required('user')
def user_only_view(request):
    return render(request, 'accounts/user_only.html')

