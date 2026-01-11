from django.http import HttpResponse

def samsung(request):
    return HttpResponse("Samsung telefonlari")

def iphone(request):
    return HttpResponse("iPhone telefonlari")

def redmi(request):
    return HttpResponse("Redmi telefonlari")
