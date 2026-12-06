from blog_app.models import Blog
from django import forms
from django.contrib.auth.models import User   # ✅ add this


class UserRegistrationForm(forms.ModelForm):
    class Meta:
        model = User   # ✅ FIXED (not 'user')
        fields = "__all__"


class AddBlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = "__all__"


class Edit_Blog_Form(forms.ModelForm):
    class Meta:
        model = Blog
        fields = "__all__"