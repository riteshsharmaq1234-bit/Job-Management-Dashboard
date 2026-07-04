from django.db import models


class JobStatus(models.TextChoices):
    DRAFT = 'Draft', 'Draft'
    REQUESTED = 'Requested', 'Requested'
    POSTED = 'Posted', 'Posted'
    FILLED = 'Filled', 'Filled'


class JobCategory(models.TextChoices):
    FULL_TIME = 'Full-Time', 'Full-Time'
    PART_TIME = 'Part-Time', 'Part-Time'
    INTERN = 'Intern', 'Intern'


class Job(models.Model):
    title = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=JobStatus.choices)
    category = models.CharField(max_length=20, choices=JobCategory.choices)
    address = models.CharField(max_length=500)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    description = models.TextField()
    profile_picture = models.ImageField(upload_to='job_profiles/')
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', '-created_at']

    def __str__(self):
        return self.title
