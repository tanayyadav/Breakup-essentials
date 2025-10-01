from django.contrib import admin
from django.urls import path
from store import views

urlpatterns = [
    path('', views.index, name='index'),
    path('signin/', views.login_view, name='signin'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('breakupessentials/', views.breakupessentials, name='breakupessentials'),
    path('contact/', views.contact, name='contact'),
    path('thankyou/', views.thankyou, name='thankyou'),
    path('cart/', views.cart, name='cart'),
    path('add-to-cart/<int:product_id>/',
         views.add_to_cart, name='add_to_cart'),
    path('update-cart/<int:product_id>/<str:action>/',
         views.update_cart_item, name='update_cart'),
]


path('contact/', views.contact, name='contact')
