from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    grade = models.CharField(max_length=10)

    def __str__(self):
        return self.name

class Course(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    students = models.ManyToManyField(Student, blank=True)

    def __str__(self):
        return self.title
