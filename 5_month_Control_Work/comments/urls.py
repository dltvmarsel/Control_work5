from django.urls import path
from .views import *

urlpatterns = [
    path('post/<int:post_id>/', comment_list_create_api_view),
    path('<int:id>/', comment_detail_api_view),
]
