from django.shortcuts import render, redirect
from django.views import generic
from django.contrib.auth import login, logout, authenticate
from .models import Movie, AppUser
from .forms import MovieForm, AppUserForm, LoginForm
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin


class MovieIndex(generic.ListView):

    template_name = "moviebook/movie_index.html"  # path to the template from the templates folder (can be shared between applications)
    context_object_name = "movies"  # we will call the list of objects in the template under this name

# this method gives us a list of movies sorted by the largest id (9,8,7...)
    def get_queryset(self):
        return Movie.objects.all().order_by("-id")

class CurrentMovie(generic.DetailView):
    model = Movie
    template_name = "moviebook/movie_detail.html"

    def post(self, request, pk):
        if request.user.is_authenticated:
            if "edit" in request.POST:
                return redirect("edit_movie", pk=self.get_object().pk)
            else:
                if not request.user.is_admin:
                    messages.info(request, "You do not have permission to delete the movie.")
                    return redirect("movie_index")
                else:
                    self.get_object().delete()
        return redirect("movie_index")

class CreateMovie(LoginRequiredMixin, generic.edit.CreateView):
    form_class = MovieForm
    template_name = "moviebook/create_movie.html"

    # Method for GET request, only displays the form
    def get(self, request):
        if not request.user.is_admin:
            messages.info(request, "You don't have permission to add a movie.")
            return redirect("movie_index")
        form = self.form_class(None)
        return render(request, self.template_name, {"form": form})

    # Method for POST request, checks the form; if it is valid, creates a new movie; if not, displays the form with an error message
    def post(self, request):
        if not request.user.is_admin:
            messages.info(request, "You don't have permission to add a movie.")
            return redirect("movie_index")
        form = self.form_class(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return redirect("movie_index")
        return render(request, self.template_name, {"form": form})

class AppUserViewRegister(generic.edit.CreateView):
    form_class = AppUserForm
    model = AppUser
    template_name = "moviebook/app_user_form.html"

    def get(self, request):
        if request.user.is_authenticated:
            messages.info(request, "You are already logged in, you cannot register.")
            return redirect("movie_index")
        else:
            form = self.form_class(None)
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        if request.user.is_authenticated:
            messages.info(request, "You are already logged in, you cannot register.")
            return redirect("movie_index")
        form = self.form_class(request.POST)
        if form.is_valid():
            app_user = form.save(commit=False)
            password = form.cleaned_data["password"]
            app_user.set_password(password)
            app_user.save()
            login(request, app_user)
            return redirect("movie_index")

        return render(request, self.template_name, {"form": form})

class AppUserViewLogin(generic.edit.CreateView):
    form_class = LoginForm
    template_name = "moviebook/app_user_form.html"

    def get(self, request):
        if request.user.is_authenticated:
            messages.info(request, "You are already logged in, you cannot log in again.")
            return redirect("movie_index")
        else:
            form = self.form_class(None)
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        if request.user.is_authenticated:
            messages.info(request, "You are already logged in, you cannot log in again.")
            return redirect("movie_index")
        form = self.form_class(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user = authenticate(email=email, password=password)
            if user:
                login(request, user)
                return redirect("movie_index")
            else:
                messages.error(request, "This account does not exist.")
        return render(request, self.template_name, {"form": form})

def logout_app_user(request):
    if request.user.is_authenticated:
        logout(request)
    else:
        messages.info(request, "You cannot log out if you are not logged in.")
    return redirect("login")


class EditMovie(LoginRequiredMixin, generic.edit.CreateView):
    form_class = MovieForm
    template_name = "moviebook/create_movie.html"

    def get(self, request, pk):
        if not request.user.is_admin:
            messages.info(request, "You don't have permission to edit the movie.")
            return redirect("movie_index")
        try:
            movie = Movie.objects.get(pk=pk)
        except:
            messages.error(request, "This movie does not exist!")
            return redirect("movie_index")
        form = self.form_class(instance=movie)
        return render(request, self.template_name, {"form": form})

    def post(self, request, pk):
        if not request.user.is_admin:
            messages.info(request, "You don't have permission to edit the movie.")
            return redirect("movie_index")
        form = self.form_class(request.POST)

        if form.is_valid():
            title = form.cleaned_data["title"]
            director = form.cleaned_data["director"]
            genre = form.cleaned_data["genre"]
            tags = form.cleaned_data["tags"]
            try:
                movie = Movie.objects.get(pk=pk)
            except:
                messages.error(request, "This movie does not exist!")
                return redirect("movie_index")
            movie.title = title
            movie.director = director
            movie.genre = genre
            movie.tags.set(tags)
            movie.save()
            return redirect("movie_detail", pk=movie.id)
        return render(request, self.template_name, {"form": form})
