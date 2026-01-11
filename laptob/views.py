from django.http import HttpResponse

def asus(request):
    return HttpResponse("Asus laptoplari")

def hp(request):
    return HttpResponse("HP laptoplari")

def apple(request):
    return HttpResponse("Apple MacBook orifxon")
