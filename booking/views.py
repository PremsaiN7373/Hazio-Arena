from django.shortcuts import render, redirect
from .forms import BookingForm

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout


# Home Page

def home(request):

    return render(request, 'home.html')


# Cricket Booking

def cricket(request):

    form = BookingForm(initial={'sport': 'Cricket'})

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    return render(request, 'cricket.html', {'form': form})


# Football Booking

def football(request):

    form = BookingForm(initial={'sport': 'Football'})

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    return render(request, 'football.html', {'form': form})


# Tennis Booking

def tennis(request):

    form = BookingForm(initial={'sport': 'Tennis'})

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    return render(request, 'tennis.html', {'form': form})


# Badminton Booking

def badminton(request):

    form = BookingForm(initial={'sport': 'Badminton'})

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    return render(request, 'badminton.html', {'form': form})


# Swimming Booking

def swimming(request):

    form = BookingForm(initial={'sport': 'Swimming'})

    if request.method == 'POST':

        form = BookingForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('success')

    return render(request, 'swimming.html', {'form': form})


# Success Page

def success(request):

    return render(request, 'success.html')


# Register Page

def register_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        return redirect('/login/')

    return render(request, 'register.html')


# Login Page

def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/')

    return render(request, 'login.html')


# Logout Page

def logout_view(request):

    logout(request)

    return redirect('/login/')