from django.urls import path
from . import views

urlpatterns = [
    # 🔥 LOGIN WEB (EL IMPORTANTE)
    path('login/', views.login_view, name='login'),

    # 🔐 LOGOUT
    path('logout/', views.logout_view, name='logout'),

    # 📝 REGISTRO
    path('register/', views.register_view, name='register'),

    # 🔌 API (opcional)
    path('api/login/', views.login, name='api_login'),
]