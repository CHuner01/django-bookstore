import json
from pathlib import Path
from django.core.management.base import BaseCommand
from catalog.models import Author, Genre, Book
from bookstore import settings


class Command(BaseCommand):
    help = 'Loads data from books.json into the database'

    def handle(self, *args, **kwargs):
        self.stdout.write(
            self.style.SUCCESS('Starting data loading process...'))

        Book.objects.all().delete()
        Author.objects.all().delete()
        Genre.objects.all().delete()
        self.stdout.write(self.style.SUCCESS('Old data cleared.'))

        json_file_path = Path(settings.BASE_DIR) / 'data' / 'books.json'
        with open(json_file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        authors_map = {}
        for author_data in data['authors']:
            author, created = Author.objects.get_or_create(
                name=author_data['name'],
                defaults={'bio': author_data.get('bio', '')}
            )
            authors_map[author.name] = author
            if created:
                self.stdout.write(f'Created author: {author.name}')

        genres_map = {}
        for genre_data in data['genres']:
            genre, created = Genre.objects.get_or_create(
                name=genre_data['name'],
                slug=genre_data['slug'],
                defaults={'description': genre_data.get('description', '')}
            )
            genres_map[genre.name] = genre
            if created:
                self.stdout.write(f'Created genre: {genre.name}')

        for book_data in data['books']:
            author = authors_map.get(book_data['author'])
            genre = genres_map.get(book_data['genre'])
            if author and genre:
                Book.objects.create(
                    title=book_data['title'],
                    text=book_data['text'],
                    pub_date=book_data['pub_date'],
                    author=author,
                    genre=genre,
                    price=book_data['price']
                )
                self.stdout.write(f'Created book: {book_data["title"]}')

        self.stdout.write(self.style.SUCCESS('Data loading complete!'))
