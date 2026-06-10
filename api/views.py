from django.shortcuts import render, redirect
from django.contrib import messages
from .models import projects, myprofile, message


def home(request):
    return render(request, 'api/home.html')


def about(request):
    profile = myprofile.objects.first()
    skills_list = []
    if profile and profile.skills:
        skills_list = [s.strip() for s in profile.skills.split(',')]
    return render(request, 'api/about.html', {'profile': profile, 'skills_list': skills_list})



def projects_view(request):
    all_projects = projects.objects.all()
    return render(request, 'api/projects.html', {'projects': all_projects})


def profile(request):
    profile = myprofile.objects.first()
    return render(request, 'api/profile.html', {'profile': profile})


def message_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        subject = request.POST.get('subject', '')
        msg = request.POST.get('message', '')

        message.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=msg,
        )
        messages.success(request, 'Your message has been sent successfully!')
        return redirect('message')

    return render(request, 'api/message.html')