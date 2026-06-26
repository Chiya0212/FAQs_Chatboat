from django.core.management.base import BaseCommand

from chatbot.models import FAQ, Topic


SAMPLE_DATA = {
    "Django Web Framework": {
        "description": "Frequently asked questions about the Django web framework.",
        "faqs": [
            {
                "question": "What is Django?",
                "answer": (
                    "Django is a high-level Python web framework that encourages "
                    "rapid development and clean, pragmatic design. It follows the "
                    "Model-View-Template (MVT) architectural pattern."
                ),
            },
            {
                "question": "How do I install Django?",
                "answer": (
                    "Install Django using pip: pip install django. "
                    "Then create a project with: django-admin startproject myproject."
                ),
            },
            {
                "question": "What is a Django model?",
                "answer": (
                    "A Django model is a Python class that defines the structure "
                    "of your database tables. Each attribute represents a database field."
                ),
            },
            {
                "question": "How do I create a superuser in Django?",
                "answer": (
                    "Run the command: python manage.py createsuperuser. "
                    "You will be prompted to enter a username, email, and password."
                ),
            },
            {
                "question": "What are class-based views in Django?",
                "answer": (
                    "Class-based views (CBVs) are view classes that provide "
                    "reusable, object-oriented ways to handle HTTP requests. "
                    "Examples include ListView, DetailView, and CreateView."
                ),
            },
        ],
    },
    "Python Programming": {
        "description": "Common questions about the Python programming language.",
        "faqs": [
            {
                "question": "What is Python used for?",
                "answer": (
                    "Python is used for web development, data science, machine learning, "
                    "automation, scripting, and more. Its simple syntax makes it popular "
                    "for beginners and professionals alike."
                ),
            },
            {
                "question": "How do I install Python packages?",
                "answer": (
                    "Use pip, the Python package manager: pip install package_name. "
                    "It is recommended to use a virtual environment for project dependencies."
                ),
            },
            {
                "question": "What is a virtual environment?",
                "answer": (
                    "A virtual environment is an isolated Python environment that lets you "
                    "manage project-specific dependencies without affecting system-wide packages."
                ),
            },
            {
                "question": "What is the difference between a list and a tuple?",
                "answer": (
                    "Lists are mutable (can be changed after creation) and use square brackets []. "
                    "Tuples are immutable (cannot be changed) and use parentheses ()."
                ),
            },
        ],
    },
}


class Command(BaseCommand):
    help = "Load sample FAQ topics and questions for demonstration."

    def handle(self, *args, **options):
        created_topics = 0
        created_faqs = 0

        for topic_name, data in SAMPLE_DATA.items():
            topic, topic_created = Topic.objects.get_or_create(
                name=topic_name,
                defaults={"description": data["description"]},
            )
            if topic_created:
                created_topics += 1

            for faq_data in data["faqs"]:
                _, faq_created = FAQ.objects.get_or_create(
                    topic=topic,
                    question=faq_data["question"],
                    defaults={"answer": faq_data["answer"]},
                )
                if faq_created:
                    created_faqs += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Sample data loaded: {created_topics} topics, {created_faqs} FAQs created."
            )
        )
