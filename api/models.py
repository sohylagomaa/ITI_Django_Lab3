from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=100)
    duration = models.IntegerField(help_text="Duration in hours")
    level = models.CharField(max_length=10)
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, related_name='courses')

    def __str__(self):
        return self.name

class Student(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    phone = models.CharField(max_length=15)
    age = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    level = models.CharField(max_length=10)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, related_name='students')

    def __str__(self):
        return f"Student #{self.id} ({self.level})"