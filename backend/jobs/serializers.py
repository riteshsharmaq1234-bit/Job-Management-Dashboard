from rest_framework import serializers

from .models import Job, JobCategory, JobStatus

ALLOWED_IMAGE_EXTENSIONS = ('jpg', 'jpeg', 'png', 'gif', 'webp')
MAX_IMAGE_SIZE_BYTES = 5 * 1024 * 1024


class JobSerializer(serializers.ModelSerializer):
    profile_picture_url = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = Job
        fields = [
            'id',
            'title',
            'status',
            'category',
            'address',
            'city',
            'state',
            'start_date',
            'end_date',
            'description',
            'profile_picture',
            'profile_picture_url',
            'display_order',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'display_order', 'created_at', 'updated_at', 'profile_picture_url']

    def get_profile_picture_url(self, obj):
        if not obj.profile_picture:
            return None
        request = self.context.get('request')
        if request:
            return request.build_absolute_uri(obj.profile_picture.url)
        return obj.profile_picture.url

    def validate_status(self, value):
        if value not in JobStatus.values:
            raise serializers.ValidationError(
                f'Invalid status. Choose from: {", ".join(JobStatus.values)}.'
            )
        return value

    def validate_category(self, value):
        if value not in JobCategory.values:
            raise serializers.ValidationError(
                f'Invalid category. Choose from: {", ".join(JobCategory.values)}.'
            )
        return value

    def validate_profile_picture(self, value):
        if value is None:
            return value

        extension = value.name.rsplit('.', 1)[-1].lower()
        if extension not in ALLOWED_IMAGE_EXTENSIONS:
            raise serializers.ValidationError(
                f'Unsupported image type. Allowed: {", ".join(ALLOWED_IMAGE_EXTENSIONS)}.'
            )

        if value.size > MAX_IMAGE_SIZE_BYTES:
            raise serializers.ValidationError('Image size must not exceed 5 MB.')

        return value

    def validate(self, attrs):
        start_date = attrs.get('start_date', getattr(self.instance, 'start_date', None))
        end_date = attrs.get('end_date', getattr(self.instance, 'end_date', None))

        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError({'end_date': 'End date cannot be earlier than start date.'})

        profile_picture = attrs.get('profile_picture')
        if self.instance is None and not profile_picture:
            raise serializers.ValidationError({'profile_picture': 'Profile picture is required.'})

        return attrs


class JobDuplicateSerializer(serializers.Serializer):
    """No input required; duplication copies the selected job."""
