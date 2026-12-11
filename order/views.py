# from django.shortcuts import render
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse, Http404
from django.shortcuts import get_object_or_404
from django.urls import reverse
from django.shortcuts import render,redirect
from .forms import OrderForm
from .forms import Services
from django import forms
from .models import Dish, Order, OrderItem, Tag, Category
from django.utils.html import escape 

from django.db import transaction

from django.views.decorators.http import require_POST

from django.db.models import Sum,Avg,Count,F
from django.db.models import Q
from django.utils import timezone

# DISHES ={
#     1: {"name": "Masala Dosa", "price": 80, "veg": True, "tag": ["crispy", "bestseller"], "about": "A south indian dish made with rice and lentil batter, filled with spiced mashed potatoes and served with coconut chutney and sambar."},
#     2: {"name": "Filter Coffee", "price": 30, "veg": True, "tag": ["hot", "refreshing"], "about": "A strong and aromatic coffee made with filter paper."},
#     3: {"name": "Idli Vada", "price": 60, "veg": True, "tag": ["healthy", "vegetarian"], "about": "A traditional south indian breakfast item made with fermented rice and lentil batter."},
#     4: {"name": "Pongal", "price": 70, "veg": True, "tag": ["comfort food", "spicy"], "about": "A savory rice dish cooked with lentils and spices."},
#     5: {"name": "biriyani", "price": 200, "veg": False, "tag": ["rich", "flavorful"], "about": "Aromatic rice dish cooked with meat or vegetables and a blend of spices."}
# }

# HOURS = {
#     "monday to friday": "9:00 AM - 7:00 PM",
#     "saturday to sunday": "10:00 AM - 5:00 PM",

# }

SERVICES={
    1: {"name": "Counter Service"},
    2: {"name": "Table Service"},
    3: {"name": "Takeaway & Delivery"}
}


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("menu")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})



# Create your views here.
def home(requests):
    menu_link = reverse("menu")
    about_link = reverse("about")
    services_link= reverse("services")
    # return HttpResponse(f"Welcome to Namma cafe<br> <a href='{menu_link}'> View Menu</a>")
    return render(requests, "order/home.html", {"menu_link": menu_link, "about_link": about_link, "services_link": services_link})

def dish(request, dish_id):
    # if dish_id not in DISHES:
    #     raise Http404("we dont have dish with that number")
    # # name, price = DISHES[dish_id]
    # # name = DISHES[dish_id]["name"] -> for dictionary
    # # price = DISHES[dish_id]["price"]
    # # return HttpResponse(f"{dish_id}:{name} costs Rs {price}")
    # return render(request, "order/dish.html", {"dish": DISHES[dish_id]})

    dish = get_object_or_404(Dish, id=dish_id)
    return render(request, "order/dish.html", {"dish": dish})

def hello(request):
    name = request.GET.get("name", "guest")
    return HttpResponse(f"Hello, {name}! you sent a {request.method} request to {request.path}")





def menu_page(request):
    # # items = ""
    # # for number, (name,price) in DISHES.items():
    # #     items += f"<li>{number}. {name}: Rs {price}</li>"
    # # return HttpResponse(f"<h1>Namma cafe menu</h1><ul>{items}</ul>")

    # dishes = [{'id': number, **dish} for number, dish in DISHES.items()]
    # return render(request, "order/menu.html", {"dishes": dishes})


    # dish = Dish.objects.all()  -> it displayes all


    # dish = Dish.objects.filter(is_available=True) #-> it displays only available dishes
    # return render(request, "order/menu.html", {"dishes": dish})


    #using shell

    dishes = Dish.objects.filter(is_available=True).select_related("category").prefetch_related("tags")

    q = request.GET.get("q" ,"").strip()
    if q:
        dishes = dishes.filter(Q(name__icontains=q) | Q(tags__name__icontains=q).distinct() | Q(about__icontains=q)).distinct()
    if request.GET.get("veg"):
        dishes = dishes.filter(veg=True)
    max_price = request.GET.get("max", "").strip()
    if max_price.isdigit():
        dishes = dishes.filter(price__lte=max_price)
    sort = request.GET.get("sort" ,"price")
    if sort not in ("price" ,"-price" ,"name"):
        sort ="price"
    
    dishes = dishes.order_by("category__position",sort)
    return render(request ,"order/menu.html",{"dishes" : dishes,"q" : q ,"veg":request.GET.get("veg") , "max_price" : max_price})



def tag_dishes(request, name):
    tag= get_object_or_404(Tag, name=name)
    dishes = tag.dishes.filter(is_available=True).select_related("category")
    return render(request ,"order/tag.html", {"tag": tag, "dishes": dishes})
    


def hello_name(request, name):
    # return HttpResponse(f"hello {name}! Welcome.")
    return render(request, "order/name.html", {"name": name})

def about(request):
    return render(request, "order/about.html")

def services(request):
    # if request.method == "POST":
    #     email = str(request.POST.get("email"))
    #     Query = str(request.POST.get("query"))
    #     Phno = int(request.POST.get("phno"))
    # return render(request, "order/services.html")

    if request.method == "POST":
        form = Services(request.POST)
        if form.is_valid():
            cleaned = form.cleaned_data
            # Process the order here (e.g., save to database or send confirmation)
            return render(request, "order/services.html", {"form": Services(), "order_success": True, "order": cleaned}, )
    else:
        form = Services()

    return render(request, "order/services.html", {"form": form})



def bill(request,dish_id, qty):
    # dish_id = int(dish_id)
    # if dish_id not in DISHES:
    #     return Http404("not available")
    # total = qty * DISHES[dish_id]["price"]
    # # return HttpResponse(f"<h1>Bill</h1> {DISHES[dish_id]['name']}: {qty} * {DISHES[dish_id]['price']} = {total}.<br> Thank You for Dining")
    # return render(request, "order/bill.html", {"dish": DISHES[dish_id], "qty": qty, "total": total})

    dish = get_object_or_404(Dish, id=dish_id)
    total = qty * dish.price
    return render(request, "order/bill.html", {"dish": dish, "qty": qty, "total": total})

def shout(request ,word):
    return HttpResponse(f"<h1>Shout</h1><p>{escape(word)}</p>")


# def order_page(request): Without Forms.py
#     if request.method == "POST":
#         dish_id = int(request.POST.get("dish_id", 0))
#         qty = int(request.POST.get("qty", 0))

#         if dish_id not in DISHES:
#             raise Http404("We dont have dish with that ID")

#         return redirect("bill",  dish_id=dish_id, qty=qty)

#     return render(request, "order/place_order.html")

# def order_page(request):
#     if request.method == "POST":
#         form = OrderForm(request.POST)
#         if form.is_valid():
#             data=form.cleaned_data
#             # return redirect("bill",  dish_id=data["dish_id"], qty=data["qty"])
#             return redirect("bill",  dish_id=data["dish"].id, qty=data["qty"])

        
#     else:
#         form = OrderForm()

#     return render(request, "order/place_order.html", {"form": form})



#using model
@login_required 
def order_page(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            messages.success(request,f" Order {order.id} placed { order.quantity} X {order.dish.name}.")
            return redirect("receipt",order_id=order.id)

        
    else:
        form = OrderForm()

    return render(request, "order/place_order.html", {"form": form})

def receipt(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "order/receipt.html", {"order": order})


def career(request):
    return render(request, "order/career.html")


@login_required 
def order_list(request):
    today= timezone.localdate()
    orders = (Order.objects.filter(created_at__date=today)
             .select_related("dish").order_by("-created_at"))
    totals = orders.aggregate(plates=Sum("quantity"), money=Sum(F("quantity") * F("dish__price")))
    
    return render(request,"order/order_list.html" ,{"orders" :orders , "totals": totals})


@require_POST
def add_to_cart(request,dish_id):
    dish= get_object_or_404(Dish, id=dish_id , is_available=True)
    cart = request.session.setdefault("cart",{})
    cart[str(dish.id)] = cart.get(str(dish.id),0)+1
    request.session["cart"] =cart
    messages.success(request,f"Added {dish.name} to your cart ")
    return redirect("menu")

def cart_page(request):
    cart = request.session.get("cart",{})
    dishes = Dish.objects.filter(id__in=cart.keys())
    lines = [{"dish":d ,"quantity":cart[str(d.id)],"total": d.price * cart[str(d.id)]} for d in dishes]
    grand = sum(line["total"] for line in lines );return render(request,"order/cart.html" ,{"lines" : lines,"grand":grand})



@require_POST
def remove_from_cart(request, dish_id):
    cart = request.session.get("cart", {})
    if cart.pop(str(dish_id), None) is not None:
        request.session["cart"] = cart
        messages.success(request, "Removed from your cart.")
    return redirect("cart")


@require_POST
def checkout(request):
    cart = request.session.get("cart", {})
    dishes = list(Dish.objects.filter(id__in=cart.keys(), is_available=True))
    if not dishes:
        messages.warning(request, "Your cart is empty.")
        return redirect("menu")
    # The order and its items are written together: if anything fails
    # halfway, none of it is kept. No order without its dishes.
    with transaction.atomic():
        order = Order.objects.create(
            customer_name=(request.POST.get("name") or "guest").strip()[:50] or "guest",
            parcel=bool(request.POST.get("parcel")),
        )
        for dish in dishes:
            OrderItem.objects.create(order=order, dish=dish,
                                     quantity=cart[str(dish.id)], price=dish.price)
    del request.session["cart"]
    messages.success(request, f"Order {order.id} placed. Thank you!")
    return redirect("receipt", order_id=order.id)


