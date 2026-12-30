from django.db import models
import uuid
from django.core.validators import MinLengthValidator

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=64, verbose_name="Ім'я користувача")
    email = models.EmailField(verbose_name="Електрона пошта")
    password = models.CharField(verbose_name="Пароль користувача", validators=[MinLengthValidator(8)], help_text="Мінімум 8 символів")
    login = models.CharField(verbose_name="Логін користувача", validators=[MinLengthValidator(8)], help_text="Мінімум 8 символів")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    update = models.DateTimeField(auto_now=True, verbose_name="Остання змінна")

    def __str__(self):
        return f"{self.name} / {self.created}"


class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts", verbose_name="Автор")
    title = models.CharField(verbose_name="Заголовок")
    content = models.TextField()
    category = models.CharField(verbose_name="Категорія")
    subcategory = models.CharField(verbose_name="підКатегорія")
    status_post = models.CharField(verbose_name="Статус")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    update = models.DateTimeField(auto_now=True, verbose_name="Остання змінна")

    def __str__(self):
        return self.title

class PostComment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_comments", verbose_name="Автор коментаря")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post_comments", verbose_name="Пост")
    text = models.TextField()

class PostLike(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_likes", verbose_name="Лайк користувача")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post_likes", verbose_name="Пост")

class PostFavorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_favorite", verbose_name="Збереження користувача")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post_favorite", verbose_name="Пост")

class PrivateMessage(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sender_user", verbose_name="Відправник")
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reсeiver_user", verbose_name="Отримувач")
    text = models.TextField(verbose_name="Текст повідомлення")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")