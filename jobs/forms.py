from django import forms
from .models import Job
from companies.models import Company


class JobForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user")
        super().__init__(*args, **kwargs)

        self.fields["company"].queryset = Company.objects.filter(
        created_by=user,
        is_active=True
    )

    class Meta:
        model = Job

        fields = [
            "company",
            "title",
            "description",
            "required_skills",
            "job_type",
            "experience_level",
            "min_salary",
            "max_salary",
            "location",
            "application_deadline",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
            "required_skills": forms.Textarea(attrs={"rows": 3}),
            "application_deadline": forms.DateInput(
                attrs={"type": "date"}
            ),
        }