from django.shortcuts import render, redirect
from .forms import ApplicationForm, ContactForm
from .utils import extract_resume_data
from django.contrib import messages


def home(request):
    return render(request, "pages/home.html")


def about(request):
    return render(request, "pages/about.html")


def services(request):
    return render(request, "pages/services.html")


def careers(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST, request.FILES)

        if form.is_valid():

            application = form.save()

            skills, summary = extract_resume_data(
                application.resume.path
            )

            application.extracted_skills = skills
            application.ai_summary = summary
            application.save()

            messages.success(
                request,
                "Your application has been submitted successfully!"
            )

            return redirect("careers")

    else:
        form = ApplicationForm()

    return render(
        request,
        "pages/careers.html",
        {"form": form},
    )


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your message has been sent successfully!"
            )

            return redirect("contact")

    else:
        form = ContactForm()

    return render(
        request,
        "pages/contact.html",
        {"form": form},
    )