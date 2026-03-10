from django import forms
from django.contrib.auth import get_user_model

User = get_user_model()

class RegistrationForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input',
        'placeholder': 'Enter your email',
        'required': True,
    }),
    label='Email Address'
    )

    password = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': '*******',
            'required': True,
        }),
        label='Password'
    )

    password2 = forms.CharField(
        min_length=8,
        widget=forms.PasswordInput(attrs={
            'class': 'form-input',
            'placeholder': '*******',
            'required': True,
        }),
        label='Confirm Password'
    )

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("A user with this email already exists.")
        return email
    
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')

        if password and password2 and password != password2:
            self.add_error("Passwords do not match.")

            return cleaned_data
        

class VerifyOTPForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input',
        'placeholder': 'Enter your email',
        'required': True,
    }),
    label='Email Address'
    )

    code = forms.CharField(
        max_length=6,
        min_length=6,
        widget=forms.TextInput(attrs={
            'class': 'form-input',
            'placeholder': 'Enter OTP code',
            'maxlength': 6,
            'required': True,
        }),
        label='Verification Code'
    )

    def clean_code(self):
        code = self.cleaned_data('code')
        if not code.isdigit():
            raise forms.ValidationError("OTP code must be numeric.")
        return code
    
class ResendOTPForm(forms.Form):
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-input',
        'placeholder': 'Enter your email',
        'required': True,
    }),
    label='Email Address'
    )