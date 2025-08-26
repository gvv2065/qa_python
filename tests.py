import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self, collector):

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_genre, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    def test_add_new_book_empty_genre(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        assert collector.get_book_genre('Гордость и предубеждение и зомби') == ''

    @pytest.mark.parametrize("book_name", [
            ("Гарри Поттер"),
            ("   "),
            ("Z"),
            ("Z" * 40),
        ])
    def test_add_new_book_valid_value_book_added(self, collector, book_name):
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()

    @pytest.mark.parametrize("book_name", [
            ("A" * 41),
            (""),
        ])
    def test_add_new_book_invalid_value_book_not_in_collector(self, collector, book_name):
        collector.add_new_book(book_name)
        assert book_name not in collector.get_books_genre()

    @pytest.mark.parametrize("genre, is_valid", [
        ('Фантастика', True),
        ('Ужасы', True),
        ('Детективы', True),
        ('Мультфильмы', True),
        ('Комедии', True),
        ('Для взрослых', False),
    ])
    def test_set_book_genre_set_only_valid_genres(self, collector, genre, is_valid):
        book_name = "Книга"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        if is_valid:
            collector.get_book_genre(book_name) == genre
        else:
            collector.get_book_genre(book_name) == ''
    
    def test_get_book_genre_return_genre(self, collector):
        book_name = "Python за час"
        book_genre = "Ужасы"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, book_genre)
        assert collector.get_book_genre(book_name) == book_genre

    def test_get_books_with_specific_genre_return_specific_genre(self, collector):
        books = [
            {'name': 'Мульт 1', 'genre': 'Мультфильмы'},
            {'name': 'Мульт 2', 'genre': 'Мультфильмы'},
            {'name': 'Детектив', 'genre': 'Детективы'},
            {'name': 'Комедия', 'genre': 'Комедии'},
        ]
        for book in books:
            collector.add_new_book(book['name'])
            collector.set_book_genre(book['name'], book['genre'])
        assert len(collector.get_books_with_specific_genre('Мультфильмы')) == 2
        assert len(collector.get_books_with_specific_genre('Детективы')) == 1
        assert len(collector.get_books_with_specific_genre('Ужасы')) == 0

    def test_get_books_genre_returns_books(self, collector):
        books = [
            {'name': 'Мульт 1', 'genre': 'Мультфильмы'},
            {'name': 'Мульт 2', 'genre': 'Мультфильмы'},
            {'name': 'Детектив', 'genre': 'Детективы'},
            {'name': 'Комедия', 'genre': 'Комедии'},
        ]
        for book in books:
            collector.add_new_book(book['name'])
            collector.set_book_genre(book['name'], book['genre'])
        assert len(collector.get_books_genre()) == len(books)

    @pytest.mark.parametrize("book_name,book_genre, is_children", [
            ("Пила", "Ужасы", False),
            ("Курятник в пентхаусе", "Детективы", False),
            ("Волшебная страна", "Мультфильмы", True),
            ("Смешные истории", "Комедии", True),
        ]
    )
    def test_get_books_for_children_exclude_adult_books(
        self, collector, book_name, book_genre, is_children
    ):
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, book_genre)
        children_books = collector.get_books_for_children()
        if is_children:
            assert book_name in children_books
        else:
            assert book_name not in children_books

    def test_add_book_in_favorites_add_two_books(self, collector):
        books_to_add = ["Книга 1", "Книга 2"]
        for book in books_to_add:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        assert collector.get_list_of_favorites_books() == books_to_add

    def test_get_list_of_favorites_books_is_empty_by_default(self, collector):
        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_book_removed(self, collector):
        book_name = "Разлюбленная книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        assert book_name in collector.get_list_of_favorites_books()
        collector.delete_book_from_favorites(book_name)
        assert book_name not in collector.get_list_of_favorites_books()
    
    @pytest.mark.parametrize("book_name, is_favorite", [
            ("Любимая книга 1", True),
            ("Любимая книга 2", True),
            ("Нелюбимая книга", False),
        ]
    )
    def test_get_list_of_favorites_books_exclude_unfavorite(
        self, collector, book_name, is_favorite
    ):
        collector.add_new_book(book_name)
        if is_favorite: collector.add_book_in_favorites(book_name)
        favorites = collector.get_list_of_favorites_books()
        
        if is_favorite:
            assert book_name in favorites
        else:
            assert book_name not in favorites