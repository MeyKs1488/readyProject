from django.core.cache import cache  # Імпортуємо кеш
from django.db.models import F
from rest_framework.views import APIView
from rest_framework.response import Response
# from .serializers import BrawlStatsSerializer
from rest_framework import status, generics
from .models import PostComment, User, Post, UserDraft, SubCategory, Category, Status
from .serializers import UserAnotherSerailizers, UserRegisterSerializers, PostCreatedSerializers, PostCommentSerializers, UserChangeSerializers, PrivateMessageSerializers, UserDetailDataSerializers, CategoryListSerializers, SubCategoryListSerializers, StatusListSerializers, PostInfoSerializers
import smtplib
import random
from django.core.mail import send_mail
from django.template.loader import render_to_string

class UserRegister(APIView):
    def post(self, request):
        serializer = UserRegisterSerializers(data=request.data)
        api_url = "http://127.0.0.1:8000"

        if serializer.is_valid():
            emailRequest = request.data.get("email")
            emailTF = User.objects.filter(email=emailRequest).exists()
            if emailTF:
                return Response({
                    "message": "Електрона пошта вже зайнята"
                }, status=401)
            else:
                user = serializer.save()
                UserDraft.objects.filter(email=emailRequest).delete()
                return Response({
                    "id": user.id,
                    "name": user.name,
                    "email": user.email,
                    "created": user.created.strftime("%Y-%m-%d"),
                    "avatar": api_url + user.avatar.url,
                }, status=200)
        else:
            return Response({
                "details": serializer.errors,
                "text": "Не валідні дані",
            }, status=400)

            # фронтенд (пошта) === перевірка на наявність пошти в базі через новий APIView === створення та відправка коду підтвердження на пошту === збереження в новій базі даних кода та електроної пошти === надсилання остального від фронтенда до старого APIView === збереження в базу даних

class Email(APIView):
    def post(self, request):
        emailRequest = request.data.get("email")
        emailTF = User.objects.filter(email=emailRequest).exists()

        if not emailRequest:
            return Response({"message": "У запиті не вказано email"}, status=401)

        if emailTF:
            return Response({
                "message": "Електрона пошта вже використовується"
            }, status=400)
        else:
            confirmation_code = random.randint(100000, 999999)
            context = {
                "confirmation_code": confirmation_code
            }
            html_content = render_to_string('welcome.html', context)
            UserDraft.objects.create(
                email=emailRequest,
                confirmation_code=confirmation_code,
            )
            send_mail(
                subject="Код підтвердження",
                message=f"Ваш код підтвердження {confirmation_code}",
                from_email=None,
                recipient_list=[emailRequest],
                fail_silently=False,
                html_message=html_content
            )
             #добавлення в базу даних кода і пошти
            return Response({
                "message": "Все окей, перевірте свою пошту"
            }, status=200)

class EmailLogin(APIView):
    def post(self, request):
        emailRequest = request.data.get("email")
        emailTF = User.objects.filter(email=emailRequest).exists()

        if not emailRequest:
            return Response({"message": "У запиті не вказано email"}, status=401)

        if emailTF:
            confirmation_code = random.randint(100000, 999999)
            context = {
                "confirmation_code": confirmation_code
            }
            html_content = render_to_string('welcome.html', context)
            UserDraft.objects.create(
                email=emailRequest,
                confirmation_code=confirmation_code,
            )
            send_mail(
                subject="Код підтвердження",
                message=f"Ваш код підтвердження {confirmation_code}",
                from_email=None,
                recipient_list=[emailRequest],
                fail_silently=False,
                html_message=html_content
            )
             #добавлення в базу даних кода і пошти
            return Response({
                "message": "Все окей, перевірте свою пошту"
            }, status=200)
        else:
            return Response({
                "message": "Електрона пошта не використовується"
            }, status=400)
        
class ConfirmationCode(APIView):
    def post(self, request):
        code = request.data.get("confirmation_code")
        email = request.data.get("email")
        emailFT = UserDraft.objects.filter(email=email).last()
        

        if not code:
            return Response(status=401)

        comparison_code = emailFT.confirmation_code
        if int(code) == int(comparison_code):
            return Response({
                "mesaage": "Електрону пошту було підтверджено"
            }, status=200)
        else:
            return Response({
                "massage": "Не правильний код підтвердження"
            }, status=400)


class UserLogin(APIView):
    def post(self, request):
        password = request.data.get("password")
        email_l = request.data.get("email")

        user = User.objects.filter(email=email_l, password=password).first()
        api_url = "http://127.0.0.1:8000"

        if user:
            return Response({
                "id": user.id,
                "name": user.name,
                "email": user.email,
                "created": user.created.strftime("%Y-%m-%d"),
                "avatar": api_url + user.avatar.url,
            }, status=200)
        else:
            return Response({"error": "Невірні дані"}, status=400)

class Back(APIView):
    def post(self, request):
        email_l = request.data.get("email")
        UserDraft.objects.filter(email=email_l).delete()
        return Response({
            "message": "Ви виконали крок назад"
        }, status=200)

class DetailDataUser(APIView):
    def get(self, request, user_id):
        # передаємо лише айді користувача
        if not user_id:
            return Response({"error": "user_id обов'язковий"}, status=400)
        # try:
        user = User.objects.get(id=user_id)
        serializers = UserDetailDataSerializers(user, context={'request': request})
        return Response(serializers.data, status=200)
        # except(ValueError, Exception):
        #     # Якщо прилетів "кривий" UUID або сталась інша системна біда
        #     return Response({"error": "Invalid ID format or server error"}, status=400)

# class SavePost(APIView):
#     def post(self, request):
#         user_id = request.data.get("user_id")
#         post_id = request.data.get("post_id")

#         user = User.objects.get(id=user_id)
#         post = Post.objects.get(id=post_id)

#         if post.saved_by.filter(id=user.id).exists():
#             post.saved_by.remove(user)
#             message = "Зереженя видалено"
#         else:
#             post.saved_by.add(user)
#             message = "Збереження створенне"
#         return Response({
#             "message": message,
#         }, status=200)


class PostCreated(APIView):
    def post(self, request):
        serializer = PostCreatedSerializers(data=request.data) 
        if serializer.is_valid():
            user_id = request.data.get("user")
            User.objects.filter(id=user_id).update(post_count=F("post_count") + 1)
            serializer.save(user_id=user_id)
            return Response(serializer.data, status=200)
        else:
            return Response({
                "message": "Вміст не відповідає вимогам"
            }, status=400)
        
class PostDelete(APIView):
    def delete(self, request):
        try: 
            post_id = request.data.get("post")
            post = Post.objects.filter(id=post_id)
            user_id = post.user_id
            post.delete()
            User.objects.filter(id=user_id).update(post_count=F("post_count") - 1)
            return Response(status=200)
        except Post.DoesNotExist: 
            return Response(status=400)
        
class PostLikeAction(APIView):
    def post(self, request):
        # передається айді поста, айді користувача котрий поставив(беремо з акаунту)
        try:
            post_id = request.data.get("post_id")
            user_id = request.data.get("user_id")

            post = Post.objects.get(id=post_id)
            user = User.objects.get(id=user_id)
            user_creator = post.user
            if post.liked_by.filter(id=user.id).exists():
                post.liked_by.remove(user)
                post.likes_count = F("likes_count") - 1

                if user.id == user_creator.id:

                    user.received_likes_count = F("received_likes_count") - 1
                    user.left_likes_count = F("left_likes_count") - 1
                
                    user.save()
                else: 
                    user_creator.received_likes_count = F("received_likes_count") - 1
                    user.left_likes_count = F("left_likes_count") - 1
                
                    user_creator.save()
                    user.save()
                post.save()

                return Response(status=200)
            else:
                post.liked_by.add(user)
                post.likes_count = F("likes_count") + 1
                
                if user.id == user_creator.id:

                    user.received_likes_count = F("received_likes_count") + 1
                    user.left_likes_count = F("left_likes_count") + 1
                
                    user.save()
                else: 
                    user_creator.received_likes_count = F("received_likes_count") + 1
                    user.left_likes_count = F("left_likes_count") + 1
                
                    user_creator.save()
                    user.save()
                post.save()

                return Response(status=200)
        except:
            return Response("PostLikeAction", status=400)

class PostSaveAction(APIView):
    def post(self, request):
        try:
            post_id = request.data.get("post_id")
            user_id = request.data.get("user_id")

            post = Post.objects.get(id=post_id)
            user = User.objects.get(id=user_id)
            if post.saved_by.filter(id=user.id).exists():
                post.saved_by.remove(user)
                post.save()
                return Response(status=200)
            else:
                post.saved_by.add(user)
                post.save()
                return Response(status=200)
        except:
            return Response("PostSaveAction", status=400)

class PostCommentView(APIView):
    def post(self, request):
        post_id = request.data.get("post_id")
        user_id = request.data.get("user_id")
        try:
            post_obj = Post.objects.get(id=post_id)
            user_sender = User.objects.get(id=user_id)
        except (Post.DoesNotExist, User.DoesNotExist):
            return Response({"error": "Пост або користувач не знайдені"}, status=404)

        post_author = post_obj.user 

        serializer = PostCommentSerializers(data=request.data, context={'request': request})
        if serializer.is_valid():
            post_obj.comments_count = F("comments_count") + 1
            post_obj.save()
            post_author.received_coments_count = F("received_coments_count") + 1
            post_author.save()
            user_sender.left_coments_count = F("left_coments_count") + 1
            user_sender.save()
            serializer.save(user=user_sender, post=post_obj)
            return Response(serializer.data, status=200)
        return Response(serializer.errors, status=400)
        
class PostCommentDelete(APIView):
    def delete(self, request):
        try:
            comment_id = request.data.get("comment_id")
            user_requesting_id = request.data.get("user_id")
            comment = PostComment.objects.select_related('post', 'user', 'post__user').get(id=comment_id)
            post = comment.post
            comment_author = comment.user
            post_author = post.user    
            post.comments_count = F("comments_count") - 1
            post.save()
            post_author.received_coments_count = F("received_coments_count") - 1
            post_author.save()
            comment_author.left_coments_count = F("left_coments_count") - 1
            comment_author.save()
            comment.delete()
            return Response({"status": "Коментар видалено"}, status=200)

        except PostComment.DoesNotExist:
            return Response({"error": "Коментар не знайдено"}, status=404)
        except Exception as e:
            return Response({"error": str(e)}, status=400)
        
class CategoryList(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializers = CategoryListSerializers(categories, many=True)
        return Response(serializers.data, status=200)

class SubCategoryList(APIView):
    def get(self, request, category):
        try:
            father = Category.objects.get(id=category)
            sub_category = father.subcategories.all()
            serializers = SubCategoryListSerializers(sub_category, many=True)
            return Response(serializers.data, status=200)
        except:
            return Response(status=400)

        # sub_category = SubCategory.objects.filter(category=category)
        # serializers = SubCategoryListSerializers(sub_category, many=True)
        # return Response(serializers.data, status=200)

class StatusList(APIView):
    def get(self, request):
        status = Status.objects.all()
        serializers = StatusListSerializers(status, many=True)
        return Response(serializers.data, status=200)

class PostInfo(APIView):
    def get(self, request, post_id):
        try:
            post = Post.objects.get(id=post_id)
            serializers = PostInfoSerializers(post, context={'request': request})
            return Response(serializers.data, status=200)
        except Post.DoesNotExist:
            # Якщо поста немає — повертаємо 404
            return Response({"error": "Пост не знайдено"}, status=404)
        except Exception as e:
            # Будь-яка інша помилка (наприклад, кривий UUID)
            return Response({"error": str(e)}, status=400)

class UserAnother(APIView):
    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            serializers = UserAnotherSerailizers(user)
            return Response(serializers.data, status=200)
        except:
            return Response("Помилка UserAnother", status=400)
        

class PageHome(APIView):
    def get(self, request):
        posts = Post.objects.all()
        serializers = PostInfoSerializers(posts, many=True, context={'request': request})
        return Response(serializers.data, status=200)

class UserChange(APIView):
    def patch(self, request):
        try:
            user_id = request.data.get("id")
            user = User.objects.get(id=user_id)
            serializer = UserChangeSerializers(user, data=request.data, partial=True)

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=200)
            else:
                print(serializer.errors)
                return Response(status=401)
        except:
            return Response("Помилка UserChange", status=400)
