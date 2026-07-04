from django.core.files.base import ContentFile
from django.db import transaction
from django.db.models import Count, F

from .models import Job


def get_next_display_order():
    last_job = Job.objects.order_by('-display_order').first()
    if last_job is None:
        return 0
    return last_job.display_order + 1


@transaction.atomic
def duplicate_job(source_job):
    """
    Create a copy of the job and place it immediately below the source job
    by shifting subsequent jobs down in display order.
    """
    insert_order = source_job.display_order + 1

    Job.objects.filter(display_order__gte=insert_order).update(
        display_order=F('display_order') + 1
    )

    duplicated = Job(
        title=source_job.title,
        status=source_job.status,
        category=source_job.category,
        address=source_job.address,
        city=source_job.city,
        state=source_job.state,
        start_date=source_job.start_date,
        end_date=source_job.end_date,
        description=source_job.description,
        display_order=insert_order,
    )

    if source_job.profile_picture:
        source_job.profile_picture.open()
        file_content = source_job.profile_picture.read()
        source_job.profile_picture.close()
        filename = source_job.profile_picture.name.rsplit('/', 1)[-1]
        duplicated.profile_picture.save(filename, ContentFile(file_content), save=False)

    duplicated.save()
    return duplicated


def get_status_distribution():
    return list(
        Job.objects.values('status')
        .annotate(count=Count('id'))
        .order_by('status')
    )


def get_city_distribution():
    return list(
        Job.objects.values('city')
        .annotate(count=Count('id'))
        .order_by('-count', 'city')
    )


def get_state_distribution():
    return list(
        Job.objects.values('state')
        .annotate(count=Count('id'))
        .order_by('-count', 'state')
    )
