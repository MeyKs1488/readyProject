from django.urls import path
from . import views

urlpatterns = [
    path("back/", views.Back.as_view()),
    path("home/", views.PageHome.as_view()),

    path("user/register/", views.UserRegister.as_view()),
    path("user/login/", views.UserLogin.as_view()),
    path("user/email/", views.Email.as_view()),
    path("user/email/login/", views.EmailLogin.as_view()),
    path("user/code/", views.ConfirmationCode.as_view()),
    path("user/<uuid:user_id>/detail/", views.DetailDataUser.as_view()),
    path("user/another/<uuid:user_id>/", views.UserAnother.as_view()),
    path("user/change", views.UserChange.as_view()),

    path("post/<uuid:post_id>/", views.PostInfo.as_view()),
    path("post/created/", views.PostCreated.as_view()),
    path("post/delete/", views.PostDelete.as_view()),
    path("post/like/", views.PostLikeAction.as_view()),
    path("post/save/", views.PostSaveAction.as_view()),
    path("post/comment/created/", views.PostCommentView.as_view()),
    path("post/comment/delete/", views.PostCommentDelete.as_view()),

    path("category/", views.CategoryList.as_view()),
    path("sub_category/<int:category>/", views.SubCategoryList.as_view()),
    path("status/", views.StatusList.as_view()),
]