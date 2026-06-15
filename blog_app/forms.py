from django import forms
from .models import massage
from django.core.validators import ValidationError

class ContactUs(forms.ModelForm):
    class Meta:
        model = massage
        fields = '__all__'


    # def clean(self):
    #     text = self.cleaned_data.get('text')
    #     massage = self.cleaned_data.get('massage')
    #     if text == massage:
    #         raise ValidationError("این پیام تکراری است" , code='invalid')