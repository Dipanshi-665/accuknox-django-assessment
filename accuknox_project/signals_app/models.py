import threading
import time
from django.db import models
from django.db import transaction
from django.db.models.signals import post_save
from django.dispatch import receiver

class TestModel(models.Model):
    name = models.CharField(max_length=100)

@receiver(post_save, sender=TestModel)
def my_signal_receiver(sender, instance, **kwargs):
    print("[Signal] Receiver started")
    time.sleep(3)
    print("[Signal] Receiver finished")
    print(f"[Signal] Thread ID: {threading.get_ident()}")
    print(f"[Signal] In transaction: {transaction.get_connection().in_atomic_block}")