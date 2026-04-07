from rest_framework import serializers
from .models import (UserProfile, Follow, City, HashTag, Post, PostContent, PostLike,
                     Review, ReviewLike, CartItem, Cart, Save, SaveItem)
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number','date_register')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user_photo', 'first_name', 'last_name', 'age', 'is_official',
                  'phone_number', 'user_network', 'description', 'date_register']


class FollowSerializer(serializers.ModelSerializer):
    following = UserProfileSimpleSerializer(many=True, read_only=True)
    follower = UserProfileSimpleSerializer(many=True, read_only=True)
    class Meta:
        model = Follow
        fields = ['following', 'follower', 'creates_date']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class HashTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = ['hashtag_name']


class PostListSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ['user', 'created_date']


class PostContentSerializer(serializers.ModelSerializer):
    post = PostListSerializer(many=True, read_only=True)
    class Meta:
        model = PostContent
        fields = ['post', 'content']


class PostLikeSerializer(serializers.ModelSerializer):
    post = PostListSerializer(many=True, read_only=True)
    class Meta:
        model = PostLike
        fields = ['post', 'like']


class CartItemSerializer(serializers.ModelSerializer):
    post = PostListSerializer(read_only = True)
    post_id = serializers.PrimaryKeyRelatedField(queryset=Post.objects.all(),
                                                    source='product')
    class Meta:
        model = CartItem
        fields = ['id', 'post','post_id','quantity']


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    class Meta:
        model = Cart
        fields = ['id', 'user', 'items']


class SaveItemSerializer(serializers.ModelSerializer):
    post = PostListSerializer(read_only = True)
    post_id = serializers.PrimaryKeyRelatedField(read_only=True,
                                                    source='product')
    class Meta:
        model = SaveItem
        fields = ['id', 'post','post_id']


class SaveSerializer(serializers.ModelSerializer):
    items = SaveItemSerializer(many=True, read_only=True)

    class Meta:
        model = Save
        fields = ['id', 'user', 'items']


class ReviewListSerializer(serializers.ModelSerializer):
    post = PostListSerializer(many=True, read_only=True)
    class Meta:
        model = Review
        fields = ['post', 'user', 'comment']


class ReviewLikeSerializer(serializers.ModelSerializer):
    review = ReviewListSerializer(read_only=True)
    class Meta:
        model = ReviewLike
        fields = ['review', 'users', 'like']


class ReviewDetailSerializer(serializers.ModelSerializer):
    post = PostListSerializer(read_only=True)
    user = UserProfileSimpleSerializer(many=True)
    review_like = ReviewLikeSerializer(many=True)
    class Meta:
        model = Review
        fields = ['post', 'user', 'comment', 'parent', 'create_date', 'review_like']


class PostDetailSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer(many=True, read_only=True)
    city = CitySerializer(many=True, read_only=True)
    hashtag = HashTagSerializer(many=True, read_only=True)
    post_like = PostLikeSerializer(many=True)
    post_review = ReviewListSerializer(many=True)
    post_content = PostContentSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ['user', 'post_content', 'city', 'hashtag', 'description', 'created_date', 'post_like', 'post_review']

