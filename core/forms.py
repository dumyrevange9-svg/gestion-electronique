from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Appareil
from .models import Commande

class CommandeForm(forms.ModelForm):

    class Meta:
        model = Commande
        fields = ['nom_client', 'adresse', 'telephone']

        
class AppareilForm(forms.ModelForm):
    class Meta:
        model = Appareil
        fields = ['nom', 'marque', 'description', 'prix']

class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control', 'placeholder':'Nom d’utilisateur'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control', 'placeholder':'Mot de passe'}))

class RegisterForm(UserCreationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control'}))