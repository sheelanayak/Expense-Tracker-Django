from .views import home_view,login_view,register_view,logout_view,ini_view,search_view,see_view,balance_view,aboutus_view,info_view
from django.urls import path

urlpatterns = [
    path('',ini_view,name="ini_view"),
    path('home/',home_view,name="home_view"),
    path('login/',login_view,name="login_view"),
    path('register/',register_view,name="register_view"),
    path('logout/',logout_view,name="logout_view"),
    path('details/<str:name>/',search_view,name="search_view"),
    path('see/',see_view,name="see_view"),
    path('balance/',balance_view,name="balance_view"),
    path('aboutus/',aboutus_view,name="aboutus_view"),
    path('info/',info_view,name="info_view"),
]