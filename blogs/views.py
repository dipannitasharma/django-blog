from django.shortcuts import render,HttpResponse

from .models import Blog

# Create your views here.

def posts_by_category(request,category_id):
    #fetch the post#
    post = Blog.objects.filter(status="Published",category=category_id)
    context={
        'post':post
    }
    
    return render(request,'posts_by_category.html',context)