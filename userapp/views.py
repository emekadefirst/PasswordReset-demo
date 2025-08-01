from django.shortcuts import render, get_object_or_404, redirect
from .models import User
import random
from django.core.cache import cache
from django.utils import timezone
from django.core.mail import send_mail
from django.contrib.auth import authenticate, login, logout
from main.settings import DEFAULT_FROM_EMAIL
from .backend import CustomBackend

auth = CustomBackend()

def reset_code():
    digits = random.sample("0123456789", 6)
    return ''.join(digits)





def request_reset(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        user = get_object_or_404(User, email=email)
        if user is not None:
            otp = reset_code()
            otp_created_at = timezone.now()

            otp_created_at_str = otp_created_at.isoformat()

            request.session["reset_otp"] = otp
            request.session["email"] = user.email
            request.session["otp_created_at"] = otp_created_at_str
            request.session["user_email"] = email
            send_mail('Forgot Password OTP',
                    f'Your OTP to reset your password is {otp}. Please use this code to complete the process.',
                    DEFAULT_FROM_EMAIL,
                    [user.email],
                    fail_silently=False
                    )
            cache.set(f'reset_otp_{email}', otp, timeout=300)
            return redirect('Verify')
            
    return render(request, 'request.html')

def verify_password(request):
    # email = request.data.get('email')
    if request.method == 'POST':
        otp = request.POST.get('otp')
        stored_otp = request.session['reset_otp']
        if otp == stored_otp:
            print(stored_otp)
            return redirect("Reset")
    return render(request, 'verify.html')
        
def reset_pass(request):
    if request.method == "POST":
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            email = request.session['email']
            user = get_object_or_404(User, email=email)
            user.set_password(password1)
            user.save()
    return render(request, 'reset.html')
    
    # if not email or not otp:
    #     return Response(
    #         {'message': 'Both email and OTP are required'}, 
    #         status=status.HTTP_400_BAD_REQUEST
    #     )
    # stored_otp = cache.get(f'reset_otp_{email}')
    # print(f"Stored OTP for {email}:", stored_otp)
    # print("Submitted OTP:", otp)

    # if stored_otp is None:
    #     return Response(
    #         {'message': 'OTP expired or invalid request'}, 
    #         status=status.HTTP_400_BAD_REQUEST
    #     )

    # if str(stored_otp) == str(otp):
    #     cache.set(f'otp_verified_{email}', True, timeout=300)
    #     return Response({'message': 'OTP verified successfully'}, status=status.HTTP_200_OK)
    # return Response({'message': 'Invalid OTP'}, status=status.HTTP_400_BAD_REQUEST)






def userpage(request):
    user = request.user
    return render(request, 'index.html', {"user": user})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')  # fixed spelling
        password = request.POST.get('password')
        if username and password:
            user = authenticate(username=username, password=password)  # fixed param name
            if user is not None:
                print(user)
                login(request, user)
                return redirect("dashboard")
    return render(request, 'login.html')

def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        if password1 == password2:
            user = User.objects.create(username=username, email=email)
            user.set_password(password1)
            user.save()
            return redirect('login')
    return render(request, 'signup.html')





