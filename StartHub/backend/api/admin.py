from django.contrib import admin
from .models import Medal, User, UserMedal, Category, SubCategory, Status, Post, PostComment, PrivateMessage, UserDraft

# Register your models here.

admin.site.register(User)
admin.site.register(Medal)
admin.site.register(UserMedal)
admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Status)
admin.site.register(Post)
admin.site.register(PostComment)
admin.site.register(PrivateMessage)
admin.site.register(UserDraft)