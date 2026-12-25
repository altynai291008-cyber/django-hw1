from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Главная страница</h1><p>Добро пожаловать в мой первый проект на Django!</p>")

def about(request):
    return HttpResponse("<h1>О нас</h1><p>Это страница с информацией о проекте.</p>")

def contacts(request):
    return HttpResponse("<h1>Контакты</h1><p>Свяжитесь со мной в Telegram!</p>")