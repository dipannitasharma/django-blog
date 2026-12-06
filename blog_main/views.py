
from django.http import HttpResponse
from django.shortcuts import redirect, render

from about.models import About
from blog_main.forms import RegistrationForm
from blogs.models import Category,Blog

def home(request):
    
    featured_post = Blog.objects.filter(is_featured=True,status='Published').order_by('updated_at')
    posts = Blog.objects.filter(is_featured=False,status='Published').order_by('-updated_at')
    #fetch about us
    try:
        about = About.objects.get()
    except About.DoesNotExist:
        about = None
    context = {
                'about':about,
                'featured_post': featured_post,
                'posts': posts}
    return render(request,'home.html',context)

def register(request):
    if request.method == 'POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('register')
    else:
        form = RegistrationForm()

    context={
        'form':form 
    }
    return render(request,'register.html',context)
