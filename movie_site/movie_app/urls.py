from django.urls import path, include
from .views import (UserProfileViewSets,
                    CountyListAPIViews,CountryDetailAPIViews,
                    DirectorListAPIViews, DirectorDetailAPIViews,
                    ActorListAPIViews, ActorDetailAPIViews,
                    GenreListAPIViews, GenreDetailAPIViews,
                    MovieListAPIViews,MovieDetailAPIView,
                    MovieLanguagesViewSets,MomentsViewSets,
                    RatingViewSets,FavoriteViewSets,
                    FavoriteMovieViewSets, HistoryViewSets,
                    RegisterView, CustomLoginView, LogoutView)
from rest_framework import routers
router = routers.SimpleRouter()
router.register(r'users', UserProfileViewSets, basename='users')
router.register(r'movielanguages', MovieLanguagesViewSets, basename='movielanguages')
router.register(r'moments', MomentsViewSets, basename='moments')
router.register(r'ratings', RatingViewSets, basename='ratings')
router.register(r'favorites', FavoriteViewSets, basename='favorites')
router.register(r'favoritemovies', FavoriteMovieViewSets, basename='favoritemovies')
router.register(r'history', HistoryViewSets, basename='history')

urlpatterns = [
    path('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('login/', CustomLoginView.as_view(), name='login'),

    path('director/', DirectorListAPIViews.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailAPIViews.as_view(), name='director_detail'),
    path('movie/', MovieListAPIViews.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIView.as_view(), name='movie_detail'),
    path('countries/', CountyListAPIViews.as_view(), name='countries_list'),
    path('countries/<int:pk>/', CountryDetailAPIViews.as_view(), name='countries_detail'),
    path('actors/', ActorListAPIViews.as_view(), name='actors_list'),
    path('actors/<int:pk>/', ActorDetailAPIViews.as_view(), name='actors_detail'),
    path('genres/', GenreListAPIViews.as_view(), name='genres_list'),
    path('genres/<int:pk>/', GenreDetailAPIViews.as_view(), name='genres_detail'),

]