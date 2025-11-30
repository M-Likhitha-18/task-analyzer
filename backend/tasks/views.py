from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import TaskSerializer
from .scoring import compute_scores, ScoringError
import json

class AnalyzeTasksView(APIView):
    def post(self, request):
        tasks = request.data
        if isinstance(tasks, dict) and "tasks" in tasks:
            tasks = tasks["tasks"]
        if not isinstance(tasks, list):
            return Response({'detail': 'Expected list of tasks'}, status=400)

        for i, t in enumerate(tasks):
            if 'id' not in t:
                t['id'] = str(i+1)

        try:
            results = compute_scores(tasks, strategy=request.query_params.get("strategy", "smart"))
        except ScoringError as e:
            return Response({'detail': str(e)}, status=400)

        return Response(TaskSerializer(results, many=True).data)

class SuggestTasksView(APIView):
    def get(self, request):
        try:
            body = request.body.decode()
            parsed = json.loads(body)
            tasks = parsed if isinstance(parsed, list) else parsed.get("tasks", parsed)
        except:
            return Response({'detail': 'Provide tasks JSON in body'}, status=400)

        for i, t in enumerate(tasks):
            if 'id' not in t:
                t['id'] = str(i+1)

        strategy = request.query_params.get("strategy", "smart")
        try:
            scored = compute_scores(tasks, strategy)
        except ScoringError as e:
            return Response({'detail': str(e)}, status=400)

        top3 = scored[:3]
        for t in top3:
            t["why"] = f"Score={t['score']} - {t['explanation']}"
        return Response({"suggestions": top3})
