import json

from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DetailView, ListView, TemplateView

from .forms import FAQForm, TopicForm
from .models import FAQ, Topic
from .services import FAQMatcher


class HomeView(TemplateView):
    template_name = "chatbot/home.html"


class TopicListView(ListView):
    model = Topic
    template_name = "chatbot/topic_list.html"
    context_object_name = "topics"


class TopicCreateView(CreateView):
    model = Topic
    form_class = TopicForm
    template_name = "chatbot/topic_form.html"
    success_url = reverse_lazy("chatbot:topic_list")


class FAQListView(ListView):
    model = FAQ
    template_name = "chatbot/faq_list.html"
    context_object_name = "faqs"

    def get_queryset(self):
        self.topic = Topic.objects.get(pk=self.kwargs["topic_id"])
        return FAQ.objects.filter(topic=self.topic)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["topic"] = self.topic
        return context


class FAQCreateView(CreateView):
    model = FAQ
    form_class = FAQForm
    template_name = "chatbot/faq_form.html"

    def get_initial(self):
        initial = super().get_initial()
        topic_id = self.kwargs.get("topic_id")
        if topic_id:
            initial["topic"] = topic_id
        return initial

    def get_success_url(self):
        return reverse_lazy("chatbot:faq_list", kwargs={"topic_id": self.object.topic_id})


class ChatView(DetailView):
    model = Topic
    template_name = "chatbot/chat.html"
    context_object_name = "topic"
    pk_url_kwarg = "topic_id"


class ChatAPIView(View):
    """Accept a user question and return the best matching FAQ answer."""

    def post(self, request, topic_id):
        try:
            payload = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"error": "Invalid JSON payload."}, status=400)

        user_question = payload.get("question", "").strip()
        if not user_question:
            return JsonResponse({"error": "Question is required."}, status=400)

        if not Topic.objects.filter(pk=topic_id).exists():
            return JsonResponse({"error": "Topic not found."}, status=404)

        faqs = list(
            FAQ.objects.filter(topic_id=topic_id).values("id", "question", "answer")
        )
        matcher = FAQMatcher()
        result = matcher.find_best_match(user_question, faqs)

        if result is None:
            return JsonResponse(
                {
                    "matched": False,
                    "answer": "No FAQs available for this topic yet.",
                    "score": 0,
                    "matched_question": None,
                }
            )

        return JsonResponse(result)
