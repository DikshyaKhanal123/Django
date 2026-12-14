import uuid
from django.db import models
from django.contrib.auth.models import User


class Base(models.Model):
    reference_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False
    )
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    created_at = models.DateTimeField(auto_now_add=True)
    
    is_delete = models.BooleanField(default=False)

    class Meta:
        abstract = True