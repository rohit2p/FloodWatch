from django.http import HttpResponseForbidden


class SameOriginWriteMiddleware:
    """Refuse cross-site writes when the browser sends Sec-Fetch-Site."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.method not in ("GET", "HEAD", "OPTIONS", "TRACE"):
            fetch_site = request.headers.get("Sec-Fetch-Site")
            if fetch_site and fetch_site not in ("same-origin", "none"):
                return HttpResponseForbidden("Cross-site form submission is not allowed.")
        return self.get_response(request)
