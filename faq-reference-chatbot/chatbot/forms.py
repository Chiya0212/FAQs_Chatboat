from django import forms

from .models import FAQ, Topic


class FAQForm(forms.ModelForm):
    class Meta:
        model = FAQ
        fields = ["topic", "question", "answer"]
        widgets = {
            "topic": forms.Select(attrs={"class": "form-control"}),
            "question": forms.TextInput(attrs={"class": "form-control", "placeholder": "Enter the question"}),
            "answer": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Enter the answer"}),
        }


class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ["name", "description"]
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Topic name"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "Brief description"}),
        }
