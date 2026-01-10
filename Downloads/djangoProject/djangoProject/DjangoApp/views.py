from django.shortcuts import render, redirect

from DjangoApp.forms import *
from DjangoApp.models import CookingClass, Chef


# Create your views here.


def base(request):
    return render(request, 'base.html')


def index(request):
    cooking_classes = CookingClass.objects.all()
    return render(request, 'index.html', {'courses': cooking_classes})


def add_instructor(request):
    if request.method == 'POST':
        form = CookingClassForm(request.POST, request.FILES)
        if form.is_valid():
            cooking_class = form.save(commit=False)
            cooking_class.image = form.cleaned_data['image']
            cooking_class.save()
            return redirect('add_instructor')
    else:
        form = CookingClassForm()
    cooking_classes = CookingClass.objects.all()
    context = {'form': form, 'courses': cooking_classes}
    return render(request, "add_instructor.html", context)
