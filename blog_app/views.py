from django.shortcuts import render, redirect
from django.views import View
from django.http import HttpResponse
from .forms import UserRegistrationForm, AddBlogForm, Edit_Blog_Form
from .models import Blog, LikeDislike, Comment

def home(request):
    return render(request, "blog_app/home.html")


def user_registration(request):
    form = UserRegistrationForm()

    if request.method == "POST":
        form = UserRegistrationForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse("User registered successfully!")

    return render(request, "blog_app/register.html", {'form': form})


class List_view(View):
    def get(self, request):
        data = Blog.objects.all()
        return render(request, "blog_app/list.html", {'data': data})


class Detail_view(View):

    def get(self, request, *args, **kwargs):
        blog = Blog.objects.get(id=kwargs['id'])

        likes = LikeDislike.objects.filter(blog=blog, is_like=True).count()
        dislikes = LikeDislike.objects.filter(blog=blog, is_like=False).count()
        comments = Comment.objects.filter(blog=blog).order_by('-created_at')

        return render(request, "blog_app/detail.html", {
            'data': blog,
            'likes': likes,
            'dislikes': dislikes,
            'comments': comments
        })


    def post(self, request, *args, **kwargs):
        blog = Blog.objects.get(id=kwargs['id'])

        # ❌ अगर user login नहीं है → कुछ मत करो (error भी नहीं आएगा)
        if not request.user.is_authenticated:
            return redirect(f"/details/{blog.id}/")

        # 👍 LIKE
        if 'like' in request.POST:
            LikeDislike.objects.update_or_create(
                user=request.user,
                blog=blog,
                defaults={'is_like': True}
            )

        # 👎 DISLIKE
        elif 'dislike' in request.POST:
            LikeDislike.objects.update_or_create(
                user=request.user,
                blog=blog,
                defaults={'is_like': False}
            )

        # 💬 COMMENT
        elif 'comment' in request.POST:
            text = request.POST.get('comment_text')
            if text:
                Comment.objects.create(
                    blog=blog,
                    user=request.user,
                    text=text
                )

        return redirect(f"/details/{blog.id}/")

class Create_view(View):
    def get(self, request):
        form = AddBlogForm()
        return render(request, "blog_app/create.html", {'form': form})

    def post(self, request):
        form = AddBlogForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('/list/')

        return render(request, "blog_app/create.html", {'form': form})


class Edit_view(View):
    def get(self, request, *args, **kwargs):
        obj = Blog.objects.get(id=kwargs['id'])
        form = Edit_Blog_Form(instance=obj)
        return render(request, "blog_app/edit.html", {'form': form})

    def post(self, request, *args, **kwargs):
        obj = Blog.objects.get(id=kwargs['id'])
        form = Edit_Blog_Form(request.POST, request.FILES, instance=obj)

        if form.is_valid():
            form.save()
            return redirect(f"/details/{obj.id}/")

        return render(request, "blog_app/edit.html", {'form': form})


class Delete_view(View):

    def get(self, request, *args, **kwargs):
        obj = Blog.objects.get(id=kwargs['id'])
        return render(request, "blog_app/delete.html", {"obj": obj})

    def post(self, request, *args, **kwargs):
        obj = Blog.objects.get(id=kwargs['id'])
        obj.delete()
        return redirect('/list/')