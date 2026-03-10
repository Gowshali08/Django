from django.shortcuts import render,redirect,get_object_or_404
from foods.models import FoodItems,customizeoption,Cart
from foods.forms import FoodForm,customizeoptionform
from .models import Cart, Order, OrderItem
from django.shortcuts import render, get_object_or_404
from django.shortcuts import get_object_or_404
from foods.utils import send_email_view

# Create your views here.
def food_details(request,id):
    fooditems=FoodItems.objects.get(id = id)
    return render(request,'foods/foodDetail.html',{'fooditems':fooditems})
def all_food(request):
    allfood=FoodItems.objects.all()
    return render(request,'foods/Allfoods.html',{'allfood':allfood})

def category_foods(request, category):
    foods = FoodItems.objects.filter(Categories=category)
    context = {
        'foods': foods,
        'category': category,
    }
    return render(request, 'foods/category.html', context)

from django.shortcuts import get_object_or_404, redirect, render
from foods.models import FoodItems, Cart

def add_to_cart(request):
    food_id = request.GET.get('food_id')

    if food_id:
        food = get_object_or_404(FoodItems, id=food_id)
        Cart.objects.create(
            food=food,
            name=food.name,
            price=food.price,
            rating=food.rating,
            food_img=food.foodpic,
        )
        return redirect('cart')

    addfood = Cart.objects.all()
    return render(request, 'foods/add_to_cart.html', {'addfood': addfood})

def edit_cart(request, cart_id):
    cart_item = get_object_or_404(Cart, id=cart_id)

    if request.method == "POST":
        action = request.POST.get("action")

        # UPDATE CART
        if action == "update":
            cart_item.quantity = request.POST.get("quantity")
            cart_item.save()
            return redirect("cart")

        # MAKE ORDER → REDIRECT TO order_detail.html
        if action == "order":
            cart_items = Cart.objects.all()

            if not cart_items.exists():
                return redirect("cart")

            total_price = 0
            for item in cart_items:
                total_price += item.price * item.quantity

            order = Order.objects.create(
                user=request.user,
                total_price=total_price
            )

            for item in cart_items:
                OrderItem.objects.create(
                    order=order,
                    food=item.food,
                    quantity=item.quantity,
                    price=item.price
                )

            cart_items.delete()

            # 🔥 THIS IS THE REDIRECT YOU WANT
            return redirect("order_detail", order_id=order.id)

    return render(request, "foods/edit_cart.html", {"item": cart_item})


def delete_cart(request, id):
    cart_item = get_object_or_404(Cart, id=id)

    if request.method == "POST":
        cart_item.delete()

    return redirect('cart')   # cart page name

def cart(request):
    addfood = Cart.objects.all()   # or filter by user if you have auth

    total_price = 0
    for item in addfood:
        total_price += item.price * item.quantity

    return render(request, 'foods/add_to_cart.html', {
        'addfood': addfood,
        'total_price': total_price
    })


def customize(request, food_type=None):
    if food_type:
        options = customizeoption.objects.filter(food_type__iexact=food_type)
    else:
        options = customizeoption.objects.all()  # or .none() if you want empty
        food_type = "default"
    
    form = customizeoptionform()
    
    return render(request, 'foods/customize2.html', {
        'food_type': food_type,
        'options': options,
        'form': form
    })


def addfood(request):
    if request.method=='POST':
        form=FoodForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('Allfoods')
    else:
        form = FoodForm()
    return render(request,'foods/addfood.html',{'form':form})
def delete_item(request, id=0):
    item = get_object_or_404(Cart, id=id)

    if request.method == "POST":
        item.delete()

    return redirect('cart')
def order_success(request):
    return render(request,"foods/order_success.html")

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, "foods/order_detail.html", {"order": order})


