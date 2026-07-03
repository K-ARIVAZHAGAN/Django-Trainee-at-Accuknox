from django.db import models

class SignalDemoModel(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
