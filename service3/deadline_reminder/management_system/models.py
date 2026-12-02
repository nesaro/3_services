import datetime
from django.db import models

class Event(models.Model):
    due = models.DateTimeField(db_index=True)
    email = models.CharField()
    title = models.CharField()
    message = models.CharField()

class Reminder(models.Model):
    event = models.ForeignKey(Event, on_delete=models.Cascade)
    days_before = models.SmallPositiveIntegerField()
    delivered_on = models.DateTimeField(null=True)

    @property
    def implicit_datetime(self):
        return self.event.due - datetime.timedelta(days=self.days_before)

    class Meta:
        unique_together = (('event', 'days_before'),)
        indexes = (Index(F("delivered_on__isnull"), name="is_delivered"),)
