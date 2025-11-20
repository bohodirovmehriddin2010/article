from django.shortcuts import render
from django.http import HttpResponse
from .models import Article

def home(request):
    articles = Article.objects.all()
    return render(request, 'home.html', {'articles': articles})

def add_article(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        image = request.POST.get('image')
        date = request.POST.get('date')

        Article.objects.create(title=title, description=description, image=image, date=date, )
        return HttpResponse("Ma'lumot qo'shildi!")

    return render(request, 'add_index.html')
