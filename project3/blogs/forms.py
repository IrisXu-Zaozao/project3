from django import forms
from .models import BlogPost

class NewPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]

class EditPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ["title", "text"]
