import datetime
from django.shortcuts import render

def add_event(title:str, msg:str, due_datetime:datetime.datetime) -> datetime.datetime:
    ...
