from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Movie, Review
from .forms import ReviewForm


def index(request):
    movies = Movie.objects.all()
    return render(request, 'movies/index.html', {'movies': movies})


def show(request, id):
    movie = get_object_or_404(Movie, pk=id)
    reviews = movie.reviews.all().order_by('-created_at')

    if request.method == 'POST':
        if request.user.is_authenticated:
            form = ReviewForm(request.POST)
            if form.is_valid():
                review = form.save(commit=False)
                review.movie = movie
                review.user = request.user
                review.save()
                return redirect('movies.show', id=movie.id)
        else:
            return redirect('accounts.login')
    else:
        form = ReviewForm()

    return render(request, 'movies/show.html', {
        'movie': movie,
        'reviews': reviews,
        'form': form,
    })


@login_required
def edit_review(request, review_id):
    review = get_object_or_404(Review, id=review_id, user=request.user)
    if request.method == "POST":
        form = ReviewForm(request.POST, instance=review)
        if form.is_valid():
            form.save()
            return redirect("movies.show", id=review.movie.id)
    else:
        form = ReviewForm(instance=review)
    return render(request, "movies/review_form.html", {"form": form, "movie": review.movie})


@login_required
def delete_review(request, review_id):
    review = get_object_or_404(Review, id=review_id, user=request.user)
    movie_id = review.movie.id
    if request.method == "POST":
        review.delete()
        return redirect("movies.show", id=movie_id)
    return render(request, "movies/review_confirm_delete.html", {"review": review})
