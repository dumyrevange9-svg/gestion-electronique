from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from .models import Appareil
from .forms import AppareilForm, LoginForm, RegisterForm

def home(request):
    return render(request, 'home.html')

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def appareil_list(request):
    appareils = Appareil.objects.all()
    return render(request, 'appareil_list.html', {'appareils': appareils})

@login_required
def appareil_detail(request, pk):
    appareil = get_object_or_404(Appareil, pk=pk)
    return render(request, 'appareil_detail.html', {'appareil': appareil})

# Vérifie si l'utilisateur est admin
def is_admin(user):
    return user.is_superuser

@login_required
@user_passes_test(is_admin)
def appareil_create(request):
    if request.method == 'POST':
        form = AppareilForm(request.POST)
        if form.is_valid():
            appareil = form.save(commit=False)
            appareil.proprietaire = request.user
            appareil.save()
            return redirect('appareil_list')
    else:
        form = AppareilForm()
    return render(request, 'appareil_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def appareil_update(request, pk):
    appareil = get_object_or_404(Appareil, pk=pk)
    if request.method == 'POST':
        form = AppareilForm(request.POST, instance=appareil)
        if form.is_valid():
            form.save()
            return redirect('appareil_detail', pk=pk)
    else:
        form = AppareilForm(instance=appareil)
    return render(request, 'appareil_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def appareil_delete(request, pk):
    appareil = get_object_or_404(Appareil, pk=pk)
    if request.method == 'POST':
        appareil.delete()
        return redirect('appareil_list')
    return render(request, 'appareil_confirm_delete.html', {'appareil': appareil})




def about(request):
    return render(request, 'about.html')


@login_required
def profile(request):
    return render(request, 'profile.html')


def contact(request):

    if request.method == 'POST':
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        message = request.POST.get('message')

        messages.success(request, "Votre message a été envoyé avec succès!")

    return render(request, 'contact.html')


from .models import Commande
from .forms import CommandeForm
from django.contrib.auth.decorators import login_required


@login_required
def commander_appareil(request, pk):

    appareil = get_object_or_404(Appareil, pk=pk)

    if request.method == 'POST':
        form = CommandeForm(request.POST)

        if form.is_valid():

            commande = form.save(commit=False)
            commande.utilisateur = request.user
            commande.appareil = appareil
            commande.save()

            return redirect('mes_commandes')

    else:
        form = CommandeForm()

    return render(request, 'commander.html', {
        'form': form,
        'appareil': appareil
    })



@login_required
def mes_commandes(request):

    commandes = Commande.objects.filter(utilisateur=request.user)

    return render(request, 'mes_commandes.html', {
        'commandes': commandes
    })