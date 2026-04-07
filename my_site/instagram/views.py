from .models import UserProfile, Follow, City, HashTag, Post, PostContent, PostLike, Review, ReviewLike, Cart, CartItem, \
    Save
from .serializers import (UserProfileSimpleSerializer, UserProfileSerializer, CitySerializer, FollowSerializer,
                          HashTagSerializer,
                          PostListSerializer, PostDetailSerializer, PostLikeSerializer, ReviewLikeSerializer,
                          ReviewListSerializer, ReviewDetailSerializer, PostContentSerializer, UserSerializer,
                          LoginSerializer, CartSerializer, CartItemSerializer, SaveItemSerializer, SaveSerializer)
from rest_framework import viewsets, generics, status
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .filters import CityFilter, HashTageFilter
from .pagination import PostSetPagination
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterView(generics.CreateAPIView):
    serializer_class = UserSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class CustomLoginView(TokenObtainPairView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
        except Exception:
            return Response({"detail": "Неверные учетные данные"}, status=status.HTTP_401_UNAUTHORIZED)

        user = serializer.validated_data
        return Response(serializer.data, status=status.HTTP_200_OK)


class LogoutView(generics.GenericAPIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)

class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSimpleSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    search_fields = ['first_name', 'last_name']

    def get_queryset(self):
        return UserProfile.objects.filter(id = self.request.user.id)

class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer

    def get_queryset(self):
        return UserProfile.objects.filter(id = self.request.user.id)

class FollowViewSet(viewsets.ModelViewSet):
    queryset = Follow.objects.all()
    serializer_class = FollowSerializer

class CityListAPIView(generics.ListAPIView):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = CityFilter

class HashTagListAPIView(generics.ListAPIView):
    queryset = HashTag.objects.all()
    serializer_class = HashTagSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = HashTageFilter

class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    ordering_fields = ['created_date']
    pagination_class = PostSetPagination

class PostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer

class PostContentListAPIView(generics.ListAPIView):
    queryset = PostContent.objects.all()
    serializer_class = PostContentSerializer

class PostLikeViewSet(viewsets.ModelViewSet):
    queryset = PostLike.objects.all()
    serializer_class = PostLikeSerializer

class ReviewListAPIView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializer

class ReviewDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewDetailSerializer

class ReviewLikeViewSet(viewsets.ModelViewSet):
    queryset = ReviewLike.objects.all()
    serializer_class = ReviewLikeSerializer

class CartViewSet(generics.RetrieveAPIView):
    serializer_class = CartSerializer

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        cart, created = Cart.objects.get_or_create(user=self.request.user)
        serializer = self.get_serializer(cart)
        return Response(serializer.data)

class CartItemViewSet(viewsets.ModelViewSet):
    serializer_class = CartItemSerializer

    def get_queryset(self):
        return CartItem.objects.filter(cart__user=self.request.user)

    def perform_create(self, serializer):
        cart, creates = Cart.objects.get_or_create(user=self.request.user)
        serializer.save(cart=cart)



class SaveViewSet(generics.RetrieveAPIView):
    serializer_class = SaveSerializer()

    def get_queryset(self):
        return Save.objects.filter(user=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        save, created = Save.objects.get_or_create(user=self.request.user)
        serializer = self.get_serializer(save)
        return Response(serializer.data)

class SaveItemViewSet(viewsets.ModelViewSet):
    serializer_class = SaveItemSerializer

    def get_queryset(self):
        return Save.objects.filter(save__user=self.request.user)

    def perform_create(self, serializer):
        save, creates = Save.objects.get_or_create(user=self.request.user)
        serializer.save(save=Save)
