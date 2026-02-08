from django.db import models

class PersonalInfo(models.Model):
    full_name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    date_of_birth = models.DateField()
    photo = models.ImageField(upload_to='profile/', blank=True, null=True)



    def __str__(self):
        return self.full_name

class ProfessionalObjective(models.Model):
    objective = models.TextField()

    def __str__(self):
        return self.objective[:50]  # first 50 chars

class Education(models.Model):
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=100)
    year_start = models.IntegerField()
    year_end = models.IntegerField()

    def __str__(self):
        return f"{self.degree} - {self.institution}"

class WorkExperience(models.Model):
    job_title = models.CharField(max_length=100)
    company = models.CharField(max_length=100)
    start_year = models.IntegerField()
    end_year = models.IntegerField()

    def __str__(self):
        return f"{self.job_title} - {self.company}"

class Skill(models.Model):
    name = models.CharField(max_length=50)
    level = models.CharField(max_length=50)  # Beginner, Intermediate, Expert

    def __str__(self):
        return f"{self.name} ({self.level})"

class Award(models.Model):
    title = models.CharField(max_length=100)
    year = models.IntegerField()

    def __str__(self):
        return f"{self.title} ({self.year})"

class Reference(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.position}"
