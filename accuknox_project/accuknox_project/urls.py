from django.contrib import admin
from django.urls import path
import threading
from django.http import HttpResponse
from django.db import transaction
from signals_app.models import TestModel

def test_view(request):
    print(f"[View] Started. Thread ID: {threading.get_ident()}")
    try:
        with transaction.atomic():
            print("[View] Creating object inside atomic transaction...")
            obj = TestModel.objects.create(name="Test")
            print("[View] Object created in code. Triggering intentional rollback...")
            raise Exception("Force Rollback")
    except Exception as e:
        print(f"[View] Caught expected exception: {e}")
    
    return HttpResponse("Check server logs for verification.")

urlpatterns = [
    path('admin/', admin.site.urls),
    path('test/', test_view),
]