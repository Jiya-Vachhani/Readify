from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login
from .models import Story, Chapter, Genre
from .utils import is_writer

# ---------------- HOME ----------------
def home(request):
    trending = Story.objects.filter(is_published=True).order_by('-views')[:5]
    return render(request, 'bookapp/home.html', {'trending': trending})


# ---------------- AUTH ----------------
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST.get('role', 'reader')

        user = User.objects.create_user(username=username, password=password)
        user.profile.role = role
        user.profile.save()

        login(request, user)
        return redirect('home')

    return render(request, 'bookapp/signup.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('home')

    return render(request, 'bookapp/login.html')


# ---------------- READER ----------------
def browse(request):
    stories = Story.objects.filter(is_published=True)
    return render(request, 'bookapp/browse.html', {'stories': stories})


def read_story(request, story_id):
    story = get_object_or_404(Story, id=story_id, is_published=True)
    story.views += 1
    story.save()
    return render(request, 'bookapp/read.html', {'story': story})


# ---------------- WRITER ----------------
@login_required
@user_passes_test(is_writer)
def writer_dashboard(request):
    stories = Story.objects.filter(author=request.user)
    return render(request, 'bookapp/writer_dashboard.html', {'stories': stories})


@login_required
@user_passes_test(is_writer)
def create_story(request):
    if request.method == "POST":
        story = Story.objects.create(
            author=request.user,
            title=request.POST['title'],
            description=request.POST['description']
        )
        return redirect('add_chapter', story.id)

    return render(request, 'bookapp/create_story.html')


@login_required
@user_passes_test(is_writer)
def add_chapter(request, story_id):
    story = get_object_or_404(Story, id=story_id, author=request.user)

    if request.method == "POST":
        Chapter.objects.create(
            story=story,
            title=request.POST['title'],
            content=request.POST['content'],
            order=story.chapters.count() + 1
        )
        return redirect('writer_dashboard')

    return render(request, 'bookapp/add_chapter.html', {'story': story})
