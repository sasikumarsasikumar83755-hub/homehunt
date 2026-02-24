from django.shortcuts import render,redirect
from .models import Property
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PropertyForm



# Create your views here.




def home(request):
    properties=Property.objects.all()
    return render(request, 'home.html',{"properties":properties})

# def Add_new_propertys(request):

#     if request.method == 'POST':
#         form = PropertyForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('home')
#         else:
#             form = PropertyForm()

#         return render(request, 'Add_new_propertys.html',{'form' : form})
    

def Add_new_propertys(request):
    if request.method == "POST":
        form = PropertyForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = PropertyForm()

    return render(request, "myapp/property_form.html", {"form": form})

    

 
        
        
        
    
    

    
    
   


# SIGNUP
def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password1 = request.POST.get("password1")
        password2 = request.POST.get("password2")

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect("signup")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("signup")

        user = User.objects.create_user(username=username, password=password1)
        messages.success(request, "Account created successfully. Please login.")
        return redirect("login")

    return render(request, "signup.html")

# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("profile")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")

# LOGOUT
def logout_view(request):
    logout(request)
    return redirect("login")

# PROFILE (protected)
@login_required
def profile_view(request):
    return render(request, "profile.html", {"user": request.user})