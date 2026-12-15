from django.shortcuts import render, redirect, get_object_or_404
from .models import Genre, Movie

def catalog(request):
    movies=Movie.objects.all()
    q=request.GET.get('q', '').strip()
    print(q)
    if q:
        movies = movies.filter(title__icontains=q)
    return render(request, 'catalog.html', {'movies': movies})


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


    
