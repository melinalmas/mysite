from django.http import HttpResponse,JsonResponse
from django.shortcuts import render

# def http_test(request):
#   return HttpResponse('<h1> http_test <h1>')

def json_test(request):
    return JsonResponse({'name_founder':'melina'})


def website_views(request):
    return HttpResponse('<h1> 😍 MY BEAUTIFUL WEBSITE 😍 <h1>')


def about_views(request):
    return HttpResponse('<h1> about _ page <h1>')

def index_view(request):
    return render(request, 'templates/index.html')