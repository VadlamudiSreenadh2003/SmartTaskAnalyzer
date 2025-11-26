import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .scoring import score_tasks
from .models import Task

@csrf_exempt
def analyze(request):
    data = json.loads(request.body)
    tasks = data.get("tasks", [])
    strategy = data.get("strategy", "smart_balance")
    result = score_tasks(tasks, strategy)
    return JsonResponse({"tasks": result})

def suggest(request):
    db_tasks = list(Task.objects.values())
    result = score_tasks(db_tasks)
    return JsonResponse({"suggestions": result[:3]})
