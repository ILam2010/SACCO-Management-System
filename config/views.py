from django.db import DatabaseError, connection
from django.http import JsonResponse


def home(request):
    return JsonResponse(
        {
            'name': 'SACCO Management System',
            'status': 'ready',
            'endpoints': {
                'admin': '/admin/',
            },
        }
    )


def health(request):
    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')
            cursor.fetchone()
    except DatabaseError:
        return JsonResponse(
            {'status': 'error', 'database': 'unavailable'},
            status=503,
        )

    return JsonResponse({'status': 'ok', 'database': 'available'})
