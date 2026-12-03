from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from . models import Product, Order, OrderItem
from . forms import CheckoutForm
from decimal import Decimal

def home(request):
    products = Product.objects.filter(is_sold=False)
    return render(request, "home.html", {"products":products})

def about(request):
    return render(request, "about.html")

def allproducts(request):
    products = Product.objects.filter(is_sold=False)
    return render(request, "allproducts.html", {"products":products})

def productdetail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "productdetail.html", {"product":product})

def addtocart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if not product.is_sold:
        cart = request.session.get("cart", [])
        if product.pk not in cart:
            cart.append(product.pk)
            request.session["cart"] = cart
    return redirect("cart")

def removefromcart(request, pk):
    cart = request.session.get("cart", [])
    if pk in cart:
        cart.remove(pk)
        request.session["cart"] = cart
    return redirect("cart")

def cart(request):
    products , total = getcartitems(request)
    return render(request, "cart.html", {"products": products, "total": total})

def getcartitems(request):
    cart_ids = request.session.get("cart", [])
    products = list(Product.objects.filter(id__in=cart_ids, is_sold=False))
    total = sum((product.price for product in products), Decimal("0.00"))
    return products, total

def checkout(request):
    products, total = getcartitems(request)
    if not products:
        return redirect("cart")

    if request.method == "POST":
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.total_amount = total
            order.save()

            for product in products:
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    price=product.price,
                )
                product.is_sold = True
                product.save(update_fields=["is_sold"])

            request.session["cart"] = []
            return render(request, "checkout.html", {"order": order})
    else:
        form = CheckoutForm()
    return render(request, "checkout.html", {"products": products, "total": total, "form": form})
                            




