from django.urls import path
from .views import userpage, login_view, register_view, request_reset, verify_password, reset_pass

urlpatterns = [
    path('dashboard', userpage, name="dashboard"),
    path('login', login_view, name="login"),
    path('register', register_view, name="signup"),
    path('request-reset', request_reset, name="request-reset"),
    path('verify', verify_password, name="Verify"),
    path('reset', reset_pass, name="Reset"),
]
