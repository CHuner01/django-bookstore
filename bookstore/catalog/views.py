from django.shortcuts import get_object_or_404, render, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.utils import timezone

from .forms import ReviewForm
from .models import Book, Genre, Cart, CartItem

from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.contrib.auth.forms import UserCreationForm


def get_published_books():
    return Book.objects.select_related('author', 'genre').filter(
        is_published=True,
        genre__is_published=True,
        author__is_published=True,
        pub_date__lte=timezone.now().date()
    )


def book_list(request):
    books = get_published_books()
    paginator = Paginator(books, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {'page_obj': page_obj}
    return render(request, 'catalog/index.html', context)


def book_detail(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if not all([book.is_published, book.genre.is_published,
                book.author.is_published]):
        pass

    reviews = book.reviews.select_related('author').all()
    form = ReviewForm()
    context = {
        'book': book,
        'reviews': reviews,
        'form': form
    }
    return render(request, 'catalog/book_detail.html', context)


def genre_books(request, genre_slug):
    genre = get_object_or_404(Genre, slug=genre_slug, is_published=True)

    books = genre.books.filter(
        is_published=True,
        author__is_published=True,
        pub_date__lte=timezone.now().date()
    )

    paginator = Paginator(books, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {
        'genre': genre,
        'page_obj': page_obj,
    }
    return render(request, 'catalog/genre.html', context)


@login_required
def add_review(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.author = request.user
            review.book = book
            review.save()
    return redirect('catalog:book_detail', book_id=book_id)


class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


@login_required
def add_to_cart(request, book_id):
    book = get_object_or_404(Book, pk=book_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, book=book)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('catalog:cart_view')


@login_required
def cart_view(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.items.select_related('book').all()

    context = {
        'cart': cart,
        'cart_items': cart_items,
    }
    return render(request, 'catalog/cart.html', context)
