# NEW FILE
# This utility function is used to extract the client's IP address from a request.

def get_client_ip(request):
    """
    Get the client's real IP address from the request.
    Handles proxies by checking the HTTP_X_FORWARDED_FOR header.
    """
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip
