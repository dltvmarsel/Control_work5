from django.urls import path
from .views import *

urlpatterns = [
    path('', post_list_create_api_view),
    path('<int:id>/', post_detail_api_view),
]
