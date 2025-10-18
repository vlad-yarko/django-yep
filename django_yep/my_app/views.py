from django.shortcuts import render
from django.http import HttpRequest, HttpResponse


def root(request: HttpRequest):
    return HttpResponse("ROOT")
