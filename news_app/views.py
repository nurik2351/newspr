from django.shortcuts import render,get_object_or_404
from .models import News,Category
# Create your views here.
def homepage(request):
    postlar = News.objects.all()
    context={
        'raxim':postlar
    }
     
    return render(request,'home.html',context)

def detail(request,id):
    title = get_object_or_404(News,id=id)
    return render(request,'deteil.html',{'nurjan':title})

def category(request,category_id):
    categories = Category.objects.all()
    category = get_object_or_404(Category,id=category_id)
    product = News.objects.filter(category=category_id)
    context = {
        'products':product,
        'categories':categories,
        'category':category
    }
    return render(request,'category.html',context)
