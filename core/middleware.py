import time
from django.shortcuts import render
from django.http import HttpResponse

class RequestLoggerMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        print(f"[REQUEST] {request.method} {request.path}")

        response = self.get_response(request)

        end_time = time.time()
        duration = end_time - start_time

        print(f"[RESPONSE] {request.path} took {duration:.4f} sec")

        return response
    
    
# class ErrorHandlerMiddleware:
#     def __init__(self, get_response):
#         self.get_response = get_response

#     def __call__(self, request):
#         try:
#             response = self.get_response(request)
#             return response
#         except Exception as e:
#             print("ERROR OCCURRED:", e)
#             return render(request, "core/error.html")