

from django.urls import path
from .views import product, next_to_page

urlpatterns = [
    path('',product),
    path('next_to_page/' ,next_to_page)

]