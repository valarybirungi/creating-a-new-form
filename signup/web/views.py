from django.shortcuts import render
from django.contrib.auth.hashers import make_password
from .models import SignupUser
from .forms import SignupForm

def signup(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = SignupUser.objects.create(
                name=form.cleaned_data['name'],
                surname=form.cleaned_data['surname'],
                country=form.cleaned_data['country'],
                city=form.cleaned_data['city'],
                email=form.cleaned_data['email'],
                login=form.cleaned_data['login'],
                password=make_password(form.cleaned_data['password']),
                terms_accepted=form.cleaned_data['terms']
            )
            context = {'success': True}
            return render(request, 'form.html', context)
    else:
        form = SignupForm()
    
    return render(request, 'form.html', {'form': form})