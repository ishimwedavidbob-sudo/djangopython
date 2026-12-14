from django import forms
from .models import Comment, Post, Profile, Tag

class BootstrapModelForm(forms.ModelForm):
    """Add Bootstrap's standard input classes to generated model fields."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            if isinstance(field.widget, forms.CheckboxSelectMultiple):
                # Django applies this class to the wrapping <ul>; Bootstrap's
                # checkboxes are styled directly below.
                field.widget.attrs["class"] = "list-unstyled m-0"
            elif isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs["class"] = "form-check-input"
            else:
                field.widget.attrs["class"] = "form-control"

class ProfileForm(BootstrapModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "location", "birth_date", "phone"]
        widgets = {"birth_date": forms.DateInput(attrs={"type": "date"})}

class PostForm(BootstrapModelForm):
    class Meta:
        model = Post
        fields = ["title", "content", "tags"]
        widgets = {"tags": forms.CheckboxSelectMultiple}

class TagForm(BootstrapModelForm):
    class Meta:
        model = Tag
        fields = ["name"]

class CommentForm(BootstrapModelForm):
    class Meta:
        model = Comment
        fields = ["name", "body"]
