from django.urls import path
from . import views, url_handlers

urlpatterns = [
    path("movie_index/", views.MovieIndex.as_view(), name="movie_index"),
    path("<int:pk>/movie_detail/", views.CurrentMovie.as_view(), name="movie_detail"),
    path("create_movie/", views.CreateMovie.as_view(), name="new_movie"),
    path("<int:pk>/edit/", views.EditMovie.as_view(), name="edit_movie"),
    path("register/", views.AppUserViewRegister.as_view(), name="registration"),
    path("login/", views.AppUserViewLogin.as_view(), name="login"),
    path("logout/", views.logout_app_user, name="logout"),
    path("", url_handlers.index_handler),
]