from django.shortcuts import redirect, render

from .models import Blog, Category

# Create your views here.

def posts_by_category(request,category_id):
    try:
        category = Category.objects.get(pk=category_id)
    except Category.DoesNotExist:
        return redirect('home')

    posts = Blog.objects.filter(status="Published",category=category)
    if not posts.exists():
        return redirect('home')

    context={
        'posts':posts,
        'category':category,
    }
    
    return render(request,'posts_by_category.html',context)