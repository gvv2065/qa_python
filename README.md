# qa_python

исправлен test_add_new_book_add_two_books

## Добавление книг
test_add_new_book_add_two_books: проверка добавления двух книг и корректности их сохранения

test_add_new_book_empty_genre: проверка установки пустого жанра по умолчанию

test_add_new_book_valid_value_book_added: проверка допустимых названий книг

test_add_new_book_invalid_value_book_not_in_collector: проверка обработки недопустимых названий

## Работа с жанрами
test_set_book_genre_set_only_valid_genres: проверка что можно устанавливать только валидные жанры

test_get_book_genre_return_genre: получение жанра конкретной книги

test_get_books_with_specific_genre_return_specific_genre: фильтрация книг по жанру

test_get_books_genre_returns_books: проверка общего списка книг с жанрами

## Фильтрация для детей
test_get_books_for_children_exclude_adult_books: проверка фильтрации книг для детей

## Избранное
test_add_book_in_favorites_add_two_books: добавление нескольких книг в избранное

test_get_list_of_favorites_books_is_empty_by_default: проверка пустого списка по умолчанию

test_delete_book_from_favorites_book_removed: удаление книги из избранного

test_get_list_of_favorites_books_exclude_unfavorite: проверка корректности отображения избранного