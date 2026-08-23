from django.contrib.auth.models import User
from django.db import models


class Photo(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="photos",
    )

    date = models.DateField()

    image_path = models.CharField(max_length=500)

    original_name = models.CharField(
        max_length=255,
        blank=True,
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "date"],
                name="one_photo_per_user_per_date",
            )
        ]

        ordering = ["-date"]

    def __str__(self):
        return f"{self.user.username} - {self.date}"