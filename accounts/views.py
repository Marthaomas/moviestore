from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import SimpleSignUpForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required

# Signup view
def signup_view(request):
    if request.method == 'POST':
        form = SimpleSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('/')
        else:
            print("DEBUG: Signup form errors ->", form.errors) 
    else:
        form = SimpleSignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})

# Login view
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home.index')
    else:
        form = AuthenticationForm()
        
    return render(request, 'accounts/login.html', {
    'form': form,
    'template_data': {'error': form.errors}
})


# Logout view
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home.index')

@login_required
def orders(request):
    template_data = {
        'title': 'Orders',
        'orders': request.user.order_set.all()
    }
    return render(request, 'accounts/orders.html', {'template_data': template_data})