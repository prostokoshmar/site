from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

# для демо збережемо лічильник у пам'яті процеса
counter = {"value": 0}

def index(request):
    return render(request, "index.html", {"count": counter["value"]})

@require_POST
def increment_api(request):
    counter["value"] += 1
    return JsonResponse({"count": counter["value"]})