from django.shortcuts import render
import os

lines = []
line_numbers = [6, 436, 452]
with open("karimzai.txt") as f:
  file_lines = f.readlines()
  for line_number in line_numbers:
    if line_number < len(file_lines):
      lines.append(file_lines[line_number].strip())
    else:
      lines.append(f"Line {line_number} does not exist.")


# Create your views here.
def index(request):
  firebase_api_key = os.environ["FIREBASE_API_KEY"]
  return render(request, "index.html", {
      'api_key': firebase_api_key,
      'lines': lines
  })
