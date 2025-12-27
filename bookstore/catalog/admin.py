from django.contrib import admin
from .models import Author, Genre, Book, Review


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_published', 'created_at')
    list_filter = ('is_published',)
    search_fields = ('name',)
    list_editable = ('is_published',)


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_published')
    list_filter = ('is_published',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ('is_published',)


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'genre', 'pub_date', 'price',
                    'is_published')
    list_filter = ('is_published', 'genre', 'author')
    search_fields = ('title', 'author__name')
    list_editable = ('is_published', 'price')
    date_hierarchy = 'pub_date'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('book', 'author', 'created_at', 'text')
    list_filter = ('created_at', 'author')
    search_fields = ('book__title', 'author__username')
