from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("dish/<int:dish_id>/", views.dish, name="dish"),
    # path("hello/", views.hello, name="hello"),
    path("menu/",views.menu_page, name="menu"),
    path("hello/<str:name>/", views.hello_name, name="hello_name"),
    path("about/",views.about,name="about"),
    path("services/", views.services, name="services"),
    path("bill/<int:dish_id>/<int:qty>/",views.bill, name="bill"),
    # path("<str:string>/",views.shout), #Placement Matters, if put it in top other pages not works it gives prioriry to first url
    path("order/", views.order_page, name="order"),
    path("order/<int:order_id>/receipt/", views.receipt, name="receipt"),
    path("career/", views.career, name="career"),
    path("orders/",views.order_list,name="order_list"),
    path("signup/",views.signup,name ="signup"),
    path("tag/<str:name>/", views.tag_dishes, name="tag"),
    path("cart/",views.cart_page,name="cart"),
    path("cart/add/<int:dish_id>/",views.add_to_cart,name="add_to_cart"),
    path("cart/remove/<int:dish_id>/",views.remove_from_cart,name="remove_from_cart"),
    path("cart/checkout/",views.checkout,name="checkout"),

]