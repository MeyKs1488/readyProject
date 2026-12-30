# Create your models here.

from django.db import models
import uuid
from django.core.validators import MinLengthValidator

# Create your models here.

class Medal(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва медалі")
    description = models.TextField(verbose_name="За що дається")
    image = models.ImageField(upload_to='medals/', verbose_name="Зображення медалі", null=True, blank=True)

class User(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    avatar = models.ImageField(upload_to='avatars/%Y/%m/', default='defaults/default-user.WebP', null=True, blank=True)
    name = models.CharField(max_length=32, verbose_name="Ім'я користувача")
    email = models.EmailField(verbose_name="Електрона пошта")
    password = models.CharField(verbose_name="Пароль користувача", validators=[MinLengthValidator(8)], help_text="Мінімум 8 символів")
    medals = models.ManyToManyField(Medal, through='UserMedal', related_name='owners', blank=True)
    received_likes_count = models.PositiveIntegerField(default=0)
    left_likes_count = models.PositiveIntegerField(default=0)
    received_coments_count = models.PositiveIntegerField(default=0)
    left_coments_count = models.PositiveIntegerField(default=0)
    post_count = models.PositiveIntegerField(default=0)
    # user_posts = models.PositiveIntegerField(default=0)
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    update = models.DateTimeField(auto_now=True, verbose_name="Остання змінна")

    def __str__(self):
        return f"{self.name} / {self.created}"
    
class UserMedal(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    medal = models.ForeignKey(Medal, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='medals_icons/', default='defaults/default-user.WebP')
    data_awarded = models.DateTimeField(auto_now_add=True)

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.category.name} -> {self.name}"

class Status(models.Model):
    name = models.CharField(max_length=100)


class Post(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts", verbose_name="Автор")
    title = models.CharField(verbose_name="Заголовок")
    content = models.TextField()
    sub_category = models.ForeignKey(SubCategory, on_delete=models.PROTECT, verbose_name="Підкатегорія", null=True, blank=True)
    status_post = models.CharField(verbose_name="Статус")
    likes_count = models.PositiveIntegerField(verbose_name="Кількість лайків", default=0)
    comments_count = models.PositiveIntegerField(verbose_name="Кількість коментарів", default=0)
    saved_by = models.ManyToManyField(User, related_name="saved_posts", blank=True)
    liked_by = models.ManyToManyField(User, related_name="liked_posts", blank=True)
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")
    update = models.DateTimeField(auto_now=True, verbose_name="Остання змінна")

    def __str__(self):
        return self.title

class PostComment(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="user_comments", verbose_name="Автор коментаря")
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name="post_comments", verbose_name="Пост")
    text = models.TextField(max_length=1000)
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

class PrivateMessage(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sender_user", verbose_name="Відправник")
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reсeiver_user", verbose_name="Отримувач")
    text = models.TextField(verbose_name="Текст повідомлення")
    created = models.DateTimeField(auto_now_add=True, verbose_name="Дата створення")

class UserDraft(models.Model):
    email = models.EmailField(verbose_name="Електрона пошта")
    confirmation_code = models.IntegerField(verbose_name="Код підтвердження")