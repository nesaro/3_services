import datetime
from  .models import Event
DAYS_BEFORE_REMINDERS: set[int] = {1,3,7} # which days to send a reminder on

def create_missing_reminders():
    """This process can be partitioned for performance e.g.:with modulo of id"""
    now = datetime.datetime.now() # XXX deal with timezone
    oldest_datetime = now - datetime.timedelta(days=max(DAYS_BEFORE_REMINDERS))
    events_to_process = Event.objects.filter(due__lte=now, due__gt=oldest_datetime).prefetch_related(Reminder) #prefetch has a memory penalty 
    for event in events_to_process:
        existing_reminders = {x.days_before:x for x in event.reminder__set.all()} # avoid second query
        all_reminders = {x:event.due - datetime.timedelta(days=x) for x in DAYS_BEFORE_REMINDERS | {0}}
        expected_reminders = {x for x in all_reminders if existing_reminders[x].implicit_datetime <= now}
        to_create = set(expected_reminders) - set(existing_reminders)
        if len(to_create) > 1:
            LOG.warning("missing old reminders for event")
            to_create = {min(to_create)}
        if not to_create:
            continue
        Reminder.objects.create(event=event, days_before=to_create.pop()) # This could be bulk added for performance, with the trade off of dealing with insertion conflicts

def deliver_reminders(**filter_kwargs):
    with transaction.atomic():
        reminders = Reminder.objects.filter(delivered_on__isnull=True, **filter_kwargs).select_for_update() # this can be done in bulk
        for reminder in reminders:
            try:
                with transaction.atomic():
                    do_actual_send() # does their api allow bulk sending?
                    reminder.delivered_on=datetime.datetime.now()
                    reminder.save()
            except Exception:
                LOG.error("Something happened in send!")
                continue

