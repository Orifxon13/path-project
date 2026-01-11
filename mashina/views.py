from django.http import HttpResponse

def glavniy(request):
    return HttpResponse("Mashina Sahifasi")

def cobalt(request):
    return HttpResponse("Cobalt mashinasi sahifasi")

def malibu(request):
    return HttpResponse("Malibu mashinasi sahifasi")

def neksiya(request):
    return HttpResponse("Neksiya mashinasi sahifasi")
