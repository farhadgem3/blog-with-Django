from django import forms
from django.contrib.auth import authenticate
from django.core.validators import ValidationError
from django.contrib.auth.models import User


class LoginForm(forms.Form):
    username = forms.CharField(max_length=100 , widget=forms.TextInput(attrs={'class': 'input100'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'input100'}))

    def clean_password(self):
        user = authenticate(username=self.cleaned_data.get('username'), password=self.cleaned_data.get('password'))
        if user is not None:
            return self.cleaned_data.get('password')
        raise ValidationError("user name or password is not correct", code='invalid_info')
    
class registerForm(forms.Form):
    username = forms.CharField(
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'input100'}),
        label="نام کاربری"
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'input100'}),
        label="ایمیل"
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input100'}),
        label="رمز عبور"
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'input100'}),
        label="تکرار رمز عبور"
    )    

    def clean_username(self):
        username = self.cleaned_data['username']
        if User.objects.filter(username=username).exists():
            raise ValidationError("نام کاربری تکراری است")
        return username

    def clean_email(self):
        email = self.cleaned_data['email']        
        if User.objects.filter(email=email).exists():
            raise ValidationError("ایمیل تکراری است")
        return email

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password2 = cleaned_data.get('password2')
        
        if password and password2 and password != password2:
            self.add_error('password2', "پسورد ها مطابقت ندارند")
        
        return cleaned_data

class EditeForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('username', 'first_name' , 'last_name' , 'email')

    def clean_email(self):
        email = self.cleaned_data['email']        
        if User.objects.filter(email=email).exists():
            raise ValidationError("ایمیل تکراری است")
        return email