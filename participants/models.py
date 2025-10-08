from django.db import models


class Family(models.Model):
    name = models.CharField(max_length=200, unique=True)
    is_confirmed = models.BooleanField(default=False)
    confirmed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Families'

    def __str__(self):
        return self.name

    def get_confirmed_count(self):
        return self.participants.filter(will_attend=True).count()

    def get_total_members(self):
        return self.participants.count()


class Participant(models.Model):
    family = models.ForeignKey(Family, on_delete=models.CASCADE, related_name='participants')
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    will_attend = models.BooleanField(default=False, help_text="Vai participar do evento?")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.family.name})"
