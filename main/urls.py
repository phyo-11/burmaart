from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about", views.about, name="about"),
    path("allproducts", views.allproducts, name="allproducts"),
    path("productdetail/<int:pk>", views.productdetail, name="productdetail"),
    path("addtocart/<int:pk>", views.addtocart , name="addtocart"),
    path("cart", views.cart, name="cart"),
    path("removefromcart/<int:pk>", views.removefromcart, name="removefromcart"),
    path("checkout", views.checkout, name="checkout"),
]