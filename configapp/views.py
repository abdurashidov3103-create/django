from django.shortcuts import render
from .models import News, Category

def news_view(request):
    news_list = News.objects.filter(is_bool=True)
    context = {
        "news":news_list,
     }
    return render(request, 'configapp/index.html',context )

def cats_view(request):
    categories = Category.objects.all()
    context = {
        "news": categories,
    }
    return render(request, 'configapp/index.html', context)
