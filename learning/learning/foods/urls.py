from django.urls import path
from foods import views
urlpatterns = [
    path('allfoods/', views.all_food, name='Allfoods'),
    path('food/<int:id>/', views.food_details, name='foodDetail'),
    path('category/<str:category>/', views.category_foods, name='category_foods'),
    path('cart/', views.cart, name='cart'),
    path('cart/add/', views.add_to_cart, name='add_cart'),
    path('cart/edit/<int:cart_id>/', views.edit_cart, name='edit_cart'),
    path("order/success/",views.order_success, name = "order_success"),
    path('cart/delete/<int:id>/', views.delete_cart, name='delete_cart'),
    path('cart/item/delete/<int:id>/', views.delete_item, name='delete_item'),
    path('foods/customize/', views.customize, name='customize_default'),
    path('foods/customize/<str:food_type>/', views.customize, name='customize'),
    path('addfood/',views.addfood,name='addfood'),
    path("order/<int:order_id>/", views.order_detail, name="order_detail")
    
    ]




