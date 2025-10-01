from django.shortcuts import render
import os

line_6 = None
with open("karimzai.txt") as f:
  line_6 = f.readlines()[5]


# Create your views here.
def index(request):
  firebase_api_key = os.environ["FIREBASE_API_KEY"]
  return render(request, "index.html", {
      'api_key': firebase_api_key,
      'line_6': line_6
  })
