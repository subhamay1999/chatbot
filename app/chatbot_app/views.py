from django.shortcuts import render
from django.http import JsonResponse
import requests
import json

def home(request):
    return render(request, "index.html")

def chat(request):
    try:
        if request.method != "POST":
            return JsonResponse({"error": "Only POST requests are allowed"}, status=405)
        
        body = json.loads(request.body)
        message = body.get("message", "").strip()
        
        if not message:
            return JsonResponse({"response": "Please enter a message."})

        # Call Flask API
        try:
            response = requests.post(
                "http://127.0.0.1:5000/chat",
                json={"message": message},
                timeout=5
            )
            response.raise_for_status()
            return JsonResponse(response.json())
        except requests.exceptions.ConnectionError:
            return JsonResponse({"response": "Bot service is not available. Please try again later."})
        except requests.exceptions.Timeout:
            return JsonResponse({"response": "Bot service timed out. Please try again."})
        except Exception as e:
            return JsonResponse({"response": f"Error communicating with bot: {str(e)}"})
    
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON in request body"}, status=400)
    except Exception as e:
        return JsonResponse({"error": f"Server error: {str(e)}"}, status=500)