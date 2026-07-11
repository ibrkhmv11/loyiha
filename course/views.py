from django.forms import models
from django.shortcuts import render , redirect
from .form import CourseForm
from .models import Course


# Create your views here.

def create_course(request):
    form = CourseForm()
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
        return redirect('royhat')
    return render(request, 'create_course.html', context = {'form': form})

def kir(request):
    return render(request, 'Kirish.html')

def royhat(request):
    courses= Course.objects.all()
    return render(request, 'royhat.html', context = {'courses': courses})

def det_course(request , id):
    courses = Course.objects.get(id = id)
    return render(request, 'det_course.html', context = {'courses': courses})

def delete_course(request , id):
    courses = Course.objects.get(id = id)
    if request.method == 'POST':
        courses = Course.objects.get(id = id)
        courses.delete()
        return redirect('royhat')
    return render(request, 'delete_course.html', context = {'courses': courses})

def update_course(request , id):
    courses = Course.objects.get(id = id)
    form = CourseForm(instance = courses)
    if request.method == 'POST':
        form = CourseForm(data = request.POST, instance = courses)
        if form.is_valid():
            form.save()
            return redirect('royhat')

    return render(
        request,
        'update_course.html',
        {
            'form': form,
            'courses': courses,
        }
    )










