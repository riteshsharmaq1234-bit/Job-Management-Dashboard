"""
Lightweight CORS middleware for local Vue.js development.

We avoid third-party packages and only allow the Vue dev server origin.
"""


class CorsMiddleware:
    ALLOWED_ORIGINS = {
        'http://localhost:5173',
        'http://127.0.0.1:5173',
        'http://localhost:8080',
        'http://127.0.0.1:8080',
    }

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        origin = request.headers.get('Origin', '')

        if request.method == 'OPTIONS' and origin in self.ALLOWED_ORIGINS:
            from django.http import HttpResponse

            response = HttpResponse()
            response['Access-Control-Allow-Origin'] = origin
            response['Access-Control-Allow-Methods'] = 'GET, POST, PUT, PATCH, DELETE, OPTIONS'
            response['Access-Control-Allow-Headers'] = 'Content-Type, Accept'
            response['Access-Control-Max-Age'] = '86400'
            return response

        response = self.get_response(request)

        if origin in self.ALLOWED_ORIGINS:
            response['Access-Control-Allow-Origin'] = origin

        return response
