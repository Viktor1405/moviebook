from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager


class Genre(models.Model):
    genre_name = models.CharField(max_length=80, verbose_name="Genre")

    def __str__(self):
        return "Genre_name: {0}".format(self.genre_name)

    class Meta:
        verbose_name = "Genre"
        verbose_name_plural = "Genre_Entities"

class Tag(models.Model):
    tag_title = models.CharField(max_length=30, verbose_name="Tags")

    def __str__(self):
        return self.tag_title

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name="Movie Title")
    director = models.CharField(max_length=180, verbose_name="Director")
    genre = models.ForeignKey(Genre, on_delete=models.SET_NULL, null=True, verbose_name="Genre")
    # New
    tags = models.ManyToManyField(Tag)

    def __str__(self):
        genre_name = self.genre.genre_name if self.genre else "Neznámy žáner"
        tag_list = ", ".join(tag.name for tag in self.tags.all()) if self.tags else "Žiadne tagy"

        return "Title: {0} | Director: {1} | Genre: {2} | Tags: {3}".format(
            self.title,
            self.director,
            genre_name,
            tag_list
        )

class Meta:
    verbose_name = "Movie"
    verbose_name_plural = "Movie_Entities"

class AppUserManager(BaseUserManager):
    # Creates a user
    def create_user(self, email, password):
        print(self.model)
        if email and password:
            user = self.model(email=self.normalize_email(email))
            user.set_password(password)
            user.save()
            return user

    # Creates an admin
    def create_superuser(self, email, password):
        user = self.create_user(email, password)
        user.is_admin = True
        user.save()
        return user

class AppUser(AbstractBaseUser):
    email = models.EmailField(max_length=300, unique=True)
    is_admin = models.BooleanField(default=False)

    class Meta:
        verbose_name = "user"
        verbose_name_plural = "users"

    objects = AppUserManager()

    USERNAME_FIELD = "email"

    def __str__(self):
        return "email: {}".format(self.email)

    @property
    def is_staff(self):
        return self.is_admin

    def has_perm(self, perm, obj=None):
        return True

    def has_module_perms(self, app_label):
        return True
