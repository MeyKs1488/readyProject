from rest_framework import serializers
from .models import User, Post, PostComment, PrivateMessage, UserMedal, Category, SubCategory, Status

class UserRegisterSerializers(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField()
    class Meta:
        model = User
        fields = ["id", "password", "email", "name", "created", "avatar"]
        extra_kwargs = {
            "password": {"write_only": True}
        }

    def get_avatar(self, obj):
        if obj.user.avatar:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.avatar.url}"
        return None    
    

    def create(self, validated_data):
        return User.objects.create(**validated_data)

class PostCreatedSerializers(serializers.ModelSerializer):

    class Meta:
        model = Post
        fields = ["id", "user", "title", "content", "sub_category", "status_post", "likes_count", "comments_count", "created"]

class PostCommentSerializers(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source="user.name")
    user = serializers.ReadOnlyField(source='user.name')
    post = serializers.ReadOnlyField(source='post.id')
    user_avatar = serializers.SerializerMethodField()

    class Meta:
        model = PostComment
        fields = ["id", "text", "created", "user", "user_name", "post", "user", "user_avatar"]

    def get_user_avatar(self, obj):
        if obj.user.avatar:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.user.avatar.url}"
        return None

class PrivateMessageSerializers(serializers.ModelSerializer):
    sender_name = serializers.ReadOnlyField(source="sender.name")
    receiver_name = serializers.ReadOnlyField(source="receiver.name")

    class Meta:
        model = PrivateMessage
        fields = ["id", "text", "sender", "receiver", "sender_name", "receiver_name", "created"]

class UserMedalSerializer(serializers.ModelSerializer):
    name = serializers.ReadOnlyField(source='medal.name')
    description = serializers.ReadOnlyField(source='medal.description')
    image = serializers.SerializerMethodField()   
    class Meta:
        model = UserMedal
        fields = ['id', 'name', 'description', 'data_awarded', "image"]

    def get_image(self, obj):
        if obj.image:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.image.url}"
        return None



# class UserProfileSerializers(serializers.ModelSerializer):
#     class Meta:
#         model = User
#         fields = ["name", "email", "created"]

class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name"]

class SubCategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = SubCategory
        fields = ["id", "name", "category"]

class StatusListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = ["id", "name"]

class PostInfoSerializers(serializers.ModelSerializer):
    user_name = serializers.ReadOnlyField(source="user.name")
    user_id = serializers.ReadOnlyField(source="user.id")
    user_avatar = serializers.SerializerMethodField()
    category = serializers.ReadOnlyField(source="sub_category.category.name")
    sub_category = serializers.ReadOnlyField(source="sub_category.name")
    comments = PostCommentSerializers(source="post_comments.all", many=True, read_only=True)
    class Meta:
        model = Post
        fields = ["id", "user_id", "user_name", "title", "content", "category", "sub_category", "status_post", "likes_count", "comments_count", "comments", "created", "saved_by", "liked_by", "user_avatar"]

    def get_user_avatar(self, obj):
        if obj.user.avatar:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.user.avatar.url}"
        return None

class UserDetailDataSerializers(serializers.ModelSerializer):
    posts = PostInfoSerializers(many=True, read_only=True)
    saved_posts = PostInfoSerializers(many=True, read_only=True)
    liked_posts = PostInfoSerializers(many=True, read_only=True)
    medals = UserMedalSerializer(source='usermedal_set', many=True, read_only=True)
    avatar = serializers.SerializerMethodField()
    class Meta:
        model = User
        fields = [
            'received_likes_count', 
            'left_likes_count', 
            'received_coments_count', 
            'left_coments_count', 
            'post_count',
            'posts',
            'saved_posts',
            'liked_posts',
            "medals",
            "avatar"
        ]

    def get_avatar(self, obj):
        if obj.avatar:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.avatar.url}"
        return None

class UserAnotherSerailizers(serializers.ModelSerializer):
    avatar = serializers.SerializerMethodField()
    class Meta:
        model = User
        fields = ["id", "name", "email", "created", "avatar"]

    def get_avatar(self, obj):
        if obj.user.avatar:
            prefix = "http://127.0.0.1:8000"
            return f"{prefix}{obj.avatar.url}"
        return None
    
class UserChangeSerializers(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["name", "id", "avatar"]

    def to_representation(self, instance):
        ret = super().to_representation(instance)
        
        # Якщо в об'єкта є аватар, формуємо правильне посилання
        if instance.avatar:
            prefix = "http://127.0.0.1:8000"
            url = instance.avatar.url
            if prefix not in url:
                ret['avatar'] = f"{prefix}{url}"
                
        return ret