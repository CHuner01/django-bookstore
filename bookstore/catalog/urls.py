from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', views.book_list, name='index'),
    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
    path('genres/<slug:genre_slug>/', views.genre_books, name='genre_books'),
    path('books/<int:book_id>/add_review/', views.add_review,
         name='add_review'),
    path('cart/add/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart_view, name='cart_view'),
]
