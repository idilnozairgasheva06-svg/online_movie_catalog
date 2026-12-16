from django.shortcuts import render, redirect, get_object_or_404
from .models import Genre, Movie

def catalog(request):
    movies=Movie.objects.all()
    genres=Genre.objects.all()
    q=request.GET.get('q', '').strip()
    if q:
        movies = movies.filter(title__icontains=q)

    genre=request.GET.get('genre_id', '')
    if genre.isdigit():
        genre=int(genre)
        movies=movies.filter(genre_id=genre)

    year_from =request.GET.get('year_from', '')
    if year_from.isdigit():
        movies=movies.filter(year__gte=year_from)

    year_to=request.GET.get('year_to', '')
    if year_to.isdigit():
        movies=movies.filter(year__lte=year_to)

    if request.GET.get('kids'):
        movies = movies.filter(for_kids=True)

    sort = request.GET.get('sort', '')
    if sort == 'best':
        movies = movies.order_by('-rating')
    elif sort == 'new':
        movies = movies.order_by('-year')

        return render(request, 'catalog.html', {
        'movies': movies,
        'genres': Genre.objects.all(),
        'selected_genre': genre,
    })
    return render(request, 'catalog.html', {'movies': movies, 'genres': genres, 'selected_genre': genre})


def create(request):
    genres=Genre.objects.all()
    if request.method=='POST':
        Movie.objects.create(
            title = request.POST.get('title'),
            genre_id = request.POST.get('genre_id'),
            year = request.POST.get('year'),
            rating = request.POST.get('rating'),
            duration = request.POST.get('duration'),
            poster = request.FILES.get('poster'),
            for_kids = request.POST.get('for_kids')=='on',
        )
        return redirect('movie_catalog')
    return render(request, 'form.html', {'title': 'Add Movie', 'genres': genres})

def update(request,pk):
    movie=get_object_or_404(Movie, pk=pk)
    genres=Genre.objects.all()
    if request.method=='POST':
        movie.title = request.POST.get('title')
        movie.genre__id = request.POST.get('genre_id')
        movie.year = request.POST.get('year')
        movie.rating = request.POST.get('rating')
        movie.duration = request.POST.get('duration')
        movie.for_kids = request.POST.get('for_kids')=='on'
        if request.FILES.get('poster'):
            movie.poster = request.FILES.get('poster')
        movie.save()
        return redirect('movie_catalog')

    return render(request, 'form.html', {'title': 'Update Movie', 'genres': genres, 'movie': movie})


def delete(request,pk):
    movie=get_object_or_404(Movie, pk=pk)
    if request.method=='POST':
        movie.delete()
        return redirect('movie_catalog')
    return render(request, 'delete.html', {'movie': movie})


    
