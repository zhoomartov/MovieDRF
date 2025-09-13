from .models import (UserProfile, Country,Director,
                     Actor, Genre, Movie,
                     MovieLanguages, Moments, Rating,
                     Favorite, FavoriteMovie, History,
                     )
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.conf import settings
import os
import joblib

model_path = os.path.join(settings.BASE_DIR, 'movie_nodel_nb.pkl')
model = joblib.load(model_path)

vector_path = os.path.join(settings.BASE_DIR, 'movie_vector.pkl')
vector = joblib.load(vector_path)


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'status', )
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


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'

class UserProfileOwnerFullNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["last_name", 'first_name']

class UserFirstReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["first_name",]


class CountryListySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name', ]


class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['director_name', ]


class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['actor_name']


class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name', ]


class MomentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Moments
        fields = ['movie', 'movie_moments']

class RatingSerializer(serializers.ModelSerializer):
    check_comments = serializers.SerializerMethodField()

    class Meta:
        model = Rating
        fields = ['user', 'parent', 'text',
                  'stars', 'created_date', 'check_comments']

    def get_check_comments(self, obj):
        return model.predict(vector.transform([obj.text]))

class MovieLanguagesSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguages
        fields = ['language', 'video']

class MovieListSerializer(serializers.ModelSerializer):
    genre = GenreListSerializer(many=True, read_only=True)
    year = serializers.DateField(format='%Y')
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['id','movie_name','movie_image',
                  'year', 'genre','country',
                  'status_movie',
                  'avg_rating',]

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()



class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountryListySerializer( read_only=True)
    genre = GenreListSerializer(many=True, read_only=True)
    director = DirectorListSerializer(many=True, read_only=True)
    actor = ActorListSerializer(many=True, read_only=True)
    year = serializers.DateField(format='%d-%m-%y')
    avg_rating = serializers.SerializerMethodField()
    count_user = serializers.SerializerMethodField()
    movie_rating = RatingSerializer(many=True, read_only=True)
    movie_moments = MomentsSerializer(many=True, read_only=True)
    movie_videos = MovieLanguagesSerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = ['movie_name','movie_image',
                  'director', 'actor', 'year',
                  'genre','country', 'types',
                  'movie_time', 'movie_trailer', 'movie_moments',
                  'description', 'movie_videos', 'status_movie',
                  'avg_rating','count_user', 'movie_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()

    def get_count_user(self, obj):
        return obj.get_count_user()



class ActorDetailSerializer(serializers.ModelSerializer):
    movies_actor = MovieListSerializer(many=True, read_only=True)
    class Meta:
        model = Actor
        fields = ['actor_name', 'bio', 'age', 'actor_image', 'movies_actor']

class DirectorDetailSerializer(serializers.ModelSerializer):
    movies_director = MovieListSerializer(many=True, read_only=True)

    class Meta:
        model = Director
        fields = ['director_name', 'bio', 'age', 'director_image', 'movies_director']


class GenreDetailSerializer(serializers.ModelSerializer):
    movies_genre = MovieListSerializer(many=True, read_only=True)

    class Meta:
        model = Genre
        fields = ['genre_name', 'movies_genre']

class CountryDetailSerializer(serializers.ModelSerializer):
    movies_country = MovieListSerializer(many=True, read_only=True)

    class Meta:
        model = Country
        fields = ['country_name', 'movies_country']


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'

class FavoriteMovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteMovie
        fields = '__all__'

class HistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = History
        fields = '__all__'
