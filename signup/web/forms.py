from django import forms
from .models import SignupUser

class SignupForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    terms = forms.BooleanField(required=True)
    
    class Meta:
        model = SignupUser
        fields = ['name', 'surname', 'country', 'city', 'email', 'login', 'password']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Name'}),
            'surname': forms.TextInput(attrs={'placeholder': 'Surname'}),
            'country': forms.TextInput(attrs={'placeholder': 'Country'}),
            'city': forms.TextInput(attrs={'placeholder': 'City'}),
            'email': forms.EmailInput(attrs={'placeholder': 'Email'}),
            'login': forms.TextInput(attrs={'placeholder': 'Login'}),
        }