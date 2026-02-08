from django.contrib import admin
from .models import PersonalInfo, ProfessionalObjective, Education, WorkExperience, Skill, Award, Reference

# Register all models so you can manage them in the admin panel
admin.site.register(PersonalInfo)
admin.site.register(ProfessionalObjective)
admin.site.register(Education)
admin.site.register(WorkExperience)
admin.site.register(Skill)
admin.site.register(Award)
admin.site.register(Reference)

