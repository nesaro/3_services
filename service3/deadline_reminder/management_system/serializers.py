from django.contrib.auth.models import Group, User
from rest_framework import serializers
from .models import Event


class EventSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = Event
        fields = ["due", "title", "email", "message"]
