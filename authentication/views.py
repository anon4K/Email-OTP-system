from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model
from .forms import RegistrationForm, VerifyOTPForm, ResendOTPForm
from .models import OTP
from .forms import VerifyOTPForm
from .email_utils import send_otp_email

User = get_user_model()


def register_page(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            
            otp_code = OTP.generate_code()
            OTP.objects.create(user=user, code=otp_code)
            
            email_sent = send_otp_email(user.email, otp_code)
            
            if email_sent:
                messages.success(request, 'Registration successful! Check your email for verification code.')
            else:
                messages.warning(request, f'Registration successful! Your code is: {otp_code} (Email sending failed)')
            
            return render(request, 'verify.html', {
                'form': VerifyOTPForm(initial={'email': user.email})
            })
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})

def verify_page(request):
    if request.method == 'POST':
        form = VerifyOTPForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            code = form.cleaned_data['code']
            
            try:
                user = User.objects.get(email=email)
                
                if user.is_email_verified:
                    messages.info(request, 'Email already verified.')
                    return redirect('verify_page')
                
                otp = OTP.objects.filter(
                    user=user,
                    code=code,
                    is_used=False
                ).order_by('-created_at').first()
                
                if not otp:
                    messages.error(request, 'Invalid verification code.')
                    return redirect('verify_page')
                
                if otp.is_expired():
                    messages.error(request, 'Code has expired. Please request a new one.')
                    return redirect('resend_page')
                
                user.is_email_verified = True
                user.save()
                
                otp.is_used = True
                otp.save()
                
                return render(request, 'success.html', {'email': user.email})
                
            except User.DoesNotExist:
                messages.error(request, 'User not found.')
                return redirect('verify_page')
    else:
        form = VerifyOTPForm()
    
    return render(request, 'verify.html', {'form': form})


def resend_page(request):
    if request.method == 'POST':
        form = ResendOTPForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            
            try:
                user = User.objects.get(email=email)
                
                if user.is_email_verified:
                    messages.info(request, 'Email already verified.')
                    return redirect('verify_page')
                
                otp_code = OTP.generate_code()
                OTP.objects.create(user=user, code=otp_code)
                
                email_sent = send_otp_email(user.email, otp_code)
                
                if email_sent:
                    messages.success(request, 'New code sent to your email!')
                else:
                    messages.warning(request, f'Your code is: {otp_code} (Email sending failed)')
                
                return render(request, 'verify.html', {
                    'form': VerifyOTPForm(initial={'email': email})
                })
                
            except User.DoesNotExist:
                messages.error(request, 'User not found.')
                return redirect('resend_page')
    else:
        form = ResendOTPForm()
    
    return render(request, 'resend.html', {'form': form})

