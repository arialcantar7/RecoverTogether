from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .models import Profile
from .forms import ProfileForm
from django.contrib import messages
from django.db import transaction

from core.forms import RegisterForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


@login_required
def dashboard(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user,
        defaults={
            "display_name": request.user.username
        }
    )

    if request.method == "POST":
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            with transaction.atomic():
                form.save()

                request.user.email = form.cleaned_data["email"]
                request.user.save(update_fields=["email"])

            messages.success(
                request,
                "Your profile has been updated."
            )

            return redirect("dashboard")

    else:
        form = ProfileForm(
            instance=profile,
            initial={
                "email": request.user.email
            }
        )

    return render(
        request,
        "accounts/dashboard.html",
        {
            "form": form,
            "profile": profile
        }
    )