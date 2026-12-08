from django.urls import path
from website.views import *             #همش رو با زدن ستاره از ویو میره برمیداره

urlpatterns = [
   # path('https-test',http_test),
    path('json-test',json_test),
    path('',website_views),
    path('home',index_views),
    path('about',about_views)
]
