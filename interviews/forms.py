
from django import forms
from django.utils import timezone
from .models import Interview


class InterviewForm(forms.ModelForm):
    scheduled_at = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
    )

    class Meta:
        model = Interview
        fields = [
            "scheduled_at",
            "duration_minutes",
            "meeting_link",
            "location",
            "notes",
        ]
        widgets = {
            "duration_minutes": forms.NumberInput(
                attrs={"min": 15, "max": 480, "step": 15}
            ),
            "meeting_link": forms.URLInput(
                attrs={"placeholder": "https://meet.google.com/..."}
            ),
            "location": forms.TextInput(
                attrs={"placeholder": "Office address or interview location"}
            ),
            "notes": forms.Textarea(attrs={"rows": 4}),
        }

    def clean_scheduled_at(self):
        value = self.cleaned_data["scheduled_at"]

        if timezone.is_naive(value):
            value = timezone.make_aware(
                value,
                timezone.get_current_timezone(),
            )

        if value <= timezone.now():
            raise forms.ValidationError(
                "Interview must be scheduled for a future date and time."
            )

        return value

    def clean_duration_minutes(self):
        value = self.cleaned_data["duration_minutes"]

        if value < 15 or value > 480:
            raise forms.ValidationError(
                "Duration must be between 15 and 480 minutes."
            )

        return value

    def clean(self):
        cleaned_data = super().clean()
        meeting_link = cleaned_data.get("meeting_link")
        location = cleaned_data.get("location")

        if not meeting_link and not location:
            raise forms.ValidationError(
                "Provide either a meeting link or an interview location."
            )

        return cleaned_data
