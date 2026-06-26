from django.urls import path

from . import views

app_name = "chatbot"

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("topics/", views.TopicListView.as_view(), name="topic_list"),
    path("topics/add/", views.TopicCreateView.as_view(), name="topic_create"),
    path("topics/<int:topic_id>/faqs/", views.FAQListView.as_view(), name="faq_list"),
    path("topics/<int:topic_id>/faqs/add/", views.FAQCreateView.as_view(), name="faq_create"),
    path("topics/<int:topic_id>/chat/", views.ChatView.as_view(), name="chat"),
    path("topics/<int:topic_id>/api/chat/", views.ChatAPIView.as_view(), name="chat_api"),
]
