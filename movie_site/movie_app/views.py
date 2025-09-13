from rest_framework import generics, status, serializers, permissions
from rest_framework_simplejwt.views import TokenObtainPairView
from .models import (UserProfile, Country,Director,
                     Actor, Genre, Movie,
                     MovieLanguages, Moments, Rating,
                     Favorite, FavoriteMovie, History
                    )
from rest_framework import viewsets
from .serializers import (UserProfileSerializer,UserSerializer,LoginSerializer,
                          CountryListySerializer,CountryDetailSerializer,
                          DirectorListSerializer, DirectorDetailSerializer,
                          ActorListSerializer,ActorDetailSerializer,
                          GenreListSerializer, GenreDetailSerializer,
                          MovieListSerializer,MovieDetailSerializer,
                          MovieLanguagesSerializer, MomentsSerializer,
                          RatingSerializer, FavoriteSerializer,
                          FavoriteMovieSerializer, HistorySerializer,
                        )
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter, SearchFilter
from .filter import MovieFilter
from rest_framework.response import Response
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


class UserProfileViewSets(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer



class CountyListAPIViews(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListySerializer

class CountryDetailAPIViews(generics.RetrieveAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer



class DirectorListAPIViews(generics.ListAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializer

class DirectorDetailAPIViews(generics.RetrieveAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializer


class ActorListAPIViews(generics.ListAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializer

class ActorDetailAPIViews(generics.RetrieveAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializer



class GenreListAPIViews(generics.ListAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreListSerializer

class GenreDetailAPIViews(generics.RetrieveAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreDetailSerializer



class MovieListAPIViews(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_class = MovieFilter
    ordering_fields = ['year']
    search_fields = ['movie_name']


class MovieDetailAPIView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializer



class MovieLanguagesViewSets(viewsets.ModelViewSet):
    queryset = MovieLanguages.objects.all()
    serializer_class = MovieLanguagesSerializer



class MomentsViewSets(viewsets.ModelViewSet):
    queryset = Moments.objects.all()
    serializer_class = MomentsSerializer



class RatingViewSets(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer



class FavoriteViewSets(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer



class FavoriteMovieViewSets(viewsets.ModelViewSet):
    queryset = FavoriteMovie.objects.all()
    serializer_class = FavoriteMovieSerializer



class HistoryViewSets(viewsets.ModelViewSet):
    queryset = History.objects.all()
    serializer_class = HistorySerializer
