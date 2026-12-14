from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, SkillCategory, Experience, Certification, ContactMessage
from django.core.mail import send_mail
from django.conf import settings


# Create your views here.
def home(request):
    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "Portfolio Inquiry").strip()
        message = request.POST.get("message", "").strip()

        ContactMessage.objects.create(
            name=name, email=email, subject=subject, message=message
        )
        try:
            send_mail(
                f"[Portfolio] {subject} - from {name}",
                f"From: {name} ({email})\n\n{message}",
                settings.MAILERS["default"]["OPTIONS"]["username"],
                ["euticus.dev@gmail.com"],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent!")
        except Exception as e:
            print("EMAIL ERROR:", repr(e))
            messages.warning(
                request, "Saved your message, though email delivery had an issue."
            )

        return redirect("/#contact")
    context = {
        "projects": Project.objects.all(),
        "skill_categories": SkillCategory.objects.all(),
        "experience": Experience.objects.all(),
        "certifications": Certification.objects.all(),
    }
    return render(request, "index.html", context)
