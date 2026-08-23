import uuid

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy

from .forms import PhotoUploadForm
from .models import Photo
from .supabase_client import supabase, SUPABASE_BUCKET


class CalendarLoginView(LoginView):
    template_name = "login.html"
    redirect_authenticated_user = True


class CalendarLogoutView(LogoutView):
    next_page = reverse_lazy("login")


@login_required
def calendar_view(request):
    return render(request, "calendar.html")


@login_required
def upload_photo(request):

    if request.method != "POST":
        return JsonResponse(
            {"error": "POST request required."},
            status=405,
        )

    form = PhotoUploadForm(request.POST, request.FILES)

    if not form.is_valid():
        return JsonResponse(
            {
                "error": "Invalid upload.",
                "details": form.errors,
            },
            status=400,
        )

    image = form.cleaned_data["image"]
    date = form.cleaned_data["date"]

    existing_photo = Photo.objects.filter(
        user=request.user,
        date=date,
    ).first()

    if existing_photo:
        return JsonResponse(
            {
                "error": (
                    "You already uploaded a photo "
                    "for this date."
                )
            },
            status=400,
        )

    extension = image.name.split(".")[-1].lower()

    filename = (
        f"{request.user.username}/"
        f"{date.year}/"
        f"{date.month:02d}/"
        f"{date.day:02d}/"
        f"{uuid.uuid4()}.{extension}"
    )

    file_bytes = image.read()

    supabase.storage.from_(
        SUPABASE_BUCKET
    ).upload(
        filename,
        file_bytes,
        {
            "content-type": image.content_type,
        },
    )

    photo = Photo.objects.create(
        user=request.user,
        date=date,
        image_path=filename,
        original_name=image.name,
    )

    return JsonResponse(
        {
            "success": True,
            "photo_id": photo.id,
            "user": request.user.username,
            "date": date.isoformat(),
        }
    )