from django.urls import path, include
from rest_framework import routers
from .views import (UserProfileListAPIView, UserProfileDetailAPIView, FollowViewSet, CityListAPIView,
                    HashTagListAPIView,
                    PostListAPIView, PostDetailAPIView, PostContentListAPIView, PostLikeViewSet, ReviewListAPIView,
                    ReviewDetailAPIView, ReviewLikeViewSet, RegisterView, CustomLoginView, LogoutView)

router = routers.SimpleRouter()
router.register(r'follow', FollowViewSet)
router.register(r'post_like', PostLikeViewSet)
router.register(r'review_like', ReviewLikeViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('user/', UserProfileListAPIView.as_view(), name='user-list'),
    path('user/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-detail'),
    path('city/', CityListAPIView.as_view(), name='city'),
    path('hashtag/', HashTagListAPIView.as_view(), name='hashtag'),
    path('post/', PostListAPIView.as_view(), name='post-list'),
    path('post/<int:pk>/', PostDetailAPIView.as_view(), name='post-detail'),
    path('post_content/', PostContentListAPIView.as_view(), name='post-list'),
    path('review/', ReviewListAPIView.as_view(), name='review-list'),
    path('review/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail')
]
