from django.shortcuts import render
import os


# Create your views here.
def index(request):
  firebase_api_key = os.environ["FIREBASE_API_KEY"]
  return render(request, "index.html", {})
