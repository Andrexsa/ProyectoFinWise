from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.shortcuts import render, redirect

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.contrib.auth import login as auth_login
from .forms import RegistroForm
from django.contrib.auth import login

# Create your views here.

def register_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save()
            login(request, user) 
            return redirect('ahorros_html')
    else:
        form = RegistroForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            return redirect('ahorros_html')  
        else:
            return render(request, 'login.html', {"error": "Credenciales inválidas"})

    return render(request, 'login.html')


# 🔐 LOGIN API (TOKEN)
@api_view(['POST'])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    try:
        user = User.objects.get(username=username)

        if not user.check_password(password):
            return Response({"error": "Contraseña incorrecta"}, status=400)

        token, _ = Token.objects.get_or_create(user=user)

        return Response({
            "token": token.key
        })

    except User.DoesNotExist:
        return Response({"error": "Usuario no existe"}, status=404)
    
# 🔐 LOGOUT API (TOKEN)
def logout_view(request):
    logout(request)
    return redirect('login')


# 🔐 REGISTRO DE USUARIOS

