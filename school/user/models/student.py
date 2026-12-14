from django.db import models

class Student(models.Model):

    # Personal information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    # Academic information
    roll_number = models.CharField(max_length=20, unique=True)
    course = models.CharField(max_length=100)
    semester = models.IntegerField()

    # Record creation date
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.first_name