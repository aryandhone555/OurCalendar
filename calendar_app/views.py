import uuid

from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.http import JsonResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from datetime import date as date_type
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
def get_photos(request):

    date_string = request.GET.get("date")

    if not date_string:
        return JsonResponse(
            {"error": "Date is required."},
            status=400,
        )

    try:
        selected_date = date_type.fromisoformat(date_string)

    except ValueError:
        return JsonResponse(
            {"error": "Invalid date."},
            status=400,
        )

    photos = Photo.objects.filter(
        date=selected_date,
        user__username__in=["aryan", "aditi"],
    ).select_related("user")

    result = {}

    for photo in photos:

        signed_url = supabase.storage.from_(
            SUPABASE_BUCKET
        ).create_signed_url(
            photo.image_path,
            10 * 60,
        )

        result[photo.user.username] = {
            "id": photo.id,
            "url": signed_url["signedURL"],
            "date": photo.date.isoformat(),
        }

    return JsonResponse({
        "date": selected_date.isoformat(),
        "photos": result,
    })


@login_required
def get_month_photos(request):

    year = request.GET.get("year")
    month = request.GET.get("month")

    if not year or not month:
        return JsonResponse(
            {"error": "Year and month are required."},
            status=400,
        )

    try:
        year = int(year)
        month = int(month)

        if month < 1 or month > 12:
            raise ValueError

    except ValueError:
        return JsonResponse(
            {"error": "Invalid year or month."},
            status=400,
        )

    photos = Photo.objects.filter(
        date__year=year,
        date__month=month,
        user__username__in=["aryan", "aditi"],
    ).select_related("user")

    result = {}

    for photo in photos:

        date_key = photo.date.isoformat()

        if date_key not in result:
            result[date_key] = {}

        signed_url = supabase.storage.from_(
            SUPABASE_BUCKET
        ).create_signed_url(
            photo.image_path,
            10 * 60,
        )

        result[date_key][photo.user.username] = (
            signed_url["signedURL"]
        )

    return JsonResponse({
        "year": year,
        "month": month,
        "photos": result,
    })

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