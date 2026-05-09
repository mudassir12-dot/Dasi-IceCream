from django.shortcuts import render,redirect
from django.http import HttpResponse
from datetime import datetime
from home.models import Contact
from django.contrib import messages
from .models import Product
from django.db.models import Q
# Create your views here.
def home(request):
    return render(request,'index.html')
    # return HttpResponse("Home page")
def about(request):
    return render(request,'about.html')
    # return HttpResponse("about page")
def services(request):
    return render(request,'services.html')
    #return HttpResponse("services page")
def contact(request):
    if request.method=="POST":
        name=request.POST.get('name')
        email=request.POST.get('email')
        message=request.POST.get('message')
        contact= Contact(name=name,email=email,message=message)
        contact.save()
        messages.success(request,"Your message has been sent")
    return render(request,'contact.html')
    #return HttpResponse("contact page")
def search(request):
    query = request.GET.get('query')

    if query:
        q = query.lower()

        # 🔥 Redirect to pages
        if "contact" in q:
            return redirect('/contact')

        if "service" in q:
            return redirect('/services')
        
        if "about" in q:
            return redirect('/about')
        """
        # 🔥 Show result flags
        if "shake" in q:
            return redirect('/services/shake')

        if "ice" in q or "cream" in q:
            return redirect('/services/icecream')

        if "family" in q:
            return redirect('/services/family')

    return render(request, 'search.html', {'result': 'notfound'})
    """
        products = Product.objects.filter(
            Q(name__icontains=q) |
            Q(description__icontains=q) |
            Q(category__icontains=q)
        )
        return render(request, 'search_results.html', {
            'products': products,
            'query': query
        })

    return render(request, 'search_results.html', {
        'products': [],
        'query': query
    })

def services_items(request, category):
    items = Product.objects.filter(category=category)

    return render(request, 'services_items.html', {
        'items': items,
        'category': category
    })
def product_detail(request, id):
    product = Product.objects.get(id=id)
    return render(request, 'product_detail.html', {'product': product})
# This is Add items to cart list 
def add_to_cart(request, id):
    cart = request.session.get('cart',{})
    if not isinstance(cart,dict):
        cart={}
    id=str(id)
    if id in cart:
        cart[id]+=1
    else:
        cart[id]=1
    
    request.session['cart'] = cart

    return redirect('/cart')
# This is cart function to get product price and product name
def cart(request):
    cart = request.session.get('cart', {})

    if not isinstance(cart, dict):
        cart = {}

    ids = cart.keys()

    products = Product.objects.filter(id__in=ids)

    cart_items = []
    total = 0

    for product in products:
        quantity = cart.get(str(product.id), 0)

        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })
def remove_from_cart(request, id):
    cart = request.session.get('cart', {})

    if not isinstance(cart, dict):
        cart = {}

    id = str(id)

    if id in cart:
        del cart[id]
    request.session['cart'] = cart

    return redirect('/cart')
def checkout(request):
    request.session['cart'] = []
    return render(request, 'checkout.html')
def decrease(request,id):
    cart=request.session.get('cart')
    if not isinstance(cart,dict):
        cart={}
    id=str(id)
    if id in cart:
        cart[id]-=1
        if cart[id] <=0:
            del cart[id]
    request.session['cart']=cart
    return redirect('/cart')

