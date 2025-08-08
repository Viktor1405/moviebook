from django.test import TestCase
from django.urls import reverse  # for testing our "movie_index" view

from .forms import MovieForm  # for testing the form
from .models import Movie, Genre, Tag  # for testing the model

class MovieTestCase(TestCase):

    def setUp(self):
        self.genre = Genre.objects.create(genre_name="Test Genre")
        self.tag1 = Tag.objects.create(tag_title="Tag 1")
        self.tag2 = Tag.objects.create(tag_title="Tag 2")

    def test_create_movie(self):
        expected_title = "Test Movie"
        expected_director = "Test Director"

        movie = Movie.objects.create(
            title=expected_title,
            director=expected_director,
            genre=self.genre,
        )
        movie.tags.add(self.tag1, self.tag2)

        self.assertEqual(movie.title, expected_title)
        self.assertEqual(movie.director, expected_director)
        self.assertEqual(movie.genre, self.genre)
        self.assertIn(self.tag1, movie.tags.all())
        self.assertIn(self.tag2, movie.tags.all())

    def test_movie_str_representation(self):
        movie = Movie.objects.create(
            title="Test Movie",
            director="Test Director",
            genre=self.genre,
        )
        movie.tags.add(self.tag1, self.tag2)

        expected_str = (
            "Title: Test Movie | Director: Test Director | Genre: Test Genre | "
            "Tags: ['Tag 1', 'Tag 2']"
        )
        self.assertEqual(str(movie), expected_str)

    def test_movie_index_view(self):
        movie = Movie.objects.create(
            title="Test Movie",
            director="Test Director",
            genre=self.genre,
        )
        movie.tags.add(self.tag1, self.tag2)
        url = reverse("movie_index")
        response = self.client.get(url)

        self.assertEqual(response.status_code, 200)
        self.assertIn(bytes(movie.title, "utf-8"), response.content)

    def test_valid_form(self):
        movie = movie = Movie.objects.create(
            title="Test Movie",
            director="Test Director",
            genre=self.genre,
        )
        data = {"title": movie.title, "director": movie.director, "genre": self.genre}
        form = MovieForm(data=data)
        self.assertTrue(form.is_valid())

    def test_invalid_form(self):
        movie = Movie.objects.create(
            title="Test Movie",
            director="",
            genre=self.genre,
        )
        data = {"title": movie.title, "director": movie.director, "genre": self.genre}
        form = MovieForm(data=data)
        self.assertFalse(form.is_valid())

