from django.shortcuts import get_object_or_404, redirect, render

from .models import Blog, Category

# Create your views here.

def posts_by_category(request,category_id):
    category = get_object_or_404(Category, pk=category_id)

    posts = Blog.objects.filter(status="Published", category=category)
    if not posts.exists():
        return redirect('home')

    context={
        'posts':posts,
        'category':category,
    }
    
    return render(request,'posts_by_category.html',context)