from django.urls import path
from store.views import *
app_name='anything'

urlpatterns=[
    path('home/',home,name='home'),
    path('products/',products,name='products'),
]