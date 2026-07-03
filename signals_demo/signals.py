import time
import threading
from django.db import connection
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import SignalDemoModel

@receiver(post_save, sender=SignalDemoModel)
def demo_post_save_handler(sender, instance, created, **kwargs):
    print("\n[Signal Receiver]")
    print(f"  Thread Name: {threading.current_thread().name}")
    print(f"  Thread ID: {threading.get_ident()}")
    print(f"  In Transaction (Atomic Block): {connection.in_atomic_block}")
    
    # Experiment 1: Synchronous check (we sleep if name is 'q1_sync_test')
    if instance.name == 'q1_sync_test':
        print("  Receiver: Simulating a heavy 2-second task...")
        time.sleep(2)
        print("  Receiver: Heavy task completed.")
    
    # Experiment 3: Transaction check (we raise an exception if name is 'q3_rollback_test')
    elif instance.name == 'q3_rollback_test':
        print("  Receiver: Raising ValueError to test transaction rollback.")
        raise ValueError("Intentional error inside receiver to force transaction rollback.")
        
    print("[Signal Receiver End]\n")
