import datetime
from django.db import models

class Event(models.Model):
    due = models.DateTimeField(db_index=True)
    email = models.CharField()
    title = models.CharField()
    message = models.CharField()

class Reminder(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    days_before = models.PositiveSmallIntegerField()
    delivered_on = models.DateTimeField(null=True, db_index=True) #expensive but no time to get the partial index

    @property
    def implicit_datetime(self) -> datetime.datetime:
        return self.event.due - datetime.timedelta(days=self.days_before)

    class Meta:
        unique_together = (('event', 'days_before'),)
        #indexes = (models.Index((models.F("delivered_on__isnull"), name="is_delivered"),)
