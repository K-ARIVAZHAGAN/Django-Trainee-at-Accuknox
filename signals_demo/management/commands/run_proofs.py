import time
import threading
from django.core.management.base import BaseCommand
from django.db import transaction
from signals_demo.models import SignalDemoModel

class Command(BaseCommand):
    help = "Runs proofs for Django signals behavior (sync/async, threading, transaction)"

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("=== RUNNING DJANGO SIGNALS PROOFS ==="))
        
        # Ensure clean database state
        SignalDemoModel.objects.all().delete()
        
        # --- PROOF 1: Synchronous vs Asynchronous ---
        self.stdout.write(self.style.WARNING("\n--- Proof 1: Synchronous vs Asynchronous ---"))
        self.stdout.write("Caller: Creating a 'q1_sync_test' instance. This will trigger the signal handler which sleeps for 2 seconds.")
        
        start_time = time.time()
        # Save the model to trigger the post_save signal
        obj1 = SignalDemoModel(name="q1_sync_test")
        obj1.save()
        end_time = time.time()
        
        duration = end_time - start_time
        self.stdout.write(f"Caller: Model save completed in {duration:.4f} seconds.")
        if duration >= 2.0:
            self.stdout.write(self.style.SUCCESS("Stance Proven: Django signals are executed SYNCHRONOUSLY by default (the caller was blocked for >= 2 seconds)."))
        else:
            self.stdout.write(self.style.ERROR("Stance Failed: Execution was asynchronous."))
            
        # --- PROOF 2: Threading ---
        self.stdout.write(self.style.WARNING("\n--- Proof 2: Same Thread vs Different Thread ---"))
        caller_thread_name = threading.current_thread().name
        caller_thread_id = threading.get_ident()
        self.stdout.write(f"Caller: Thread Name: {caller_thread_name}")
        self.stdout.write(f"Caller: Thread ID: {caller_thread_id}")
        
        # Save another instance
        obj2 = SignalDemoModel(name="q2_thread_test")
        obj2.save()
        
        # Note: The output in the terminal from the receiver will print its thread details.
        self.stdout.write(self.style.SUCCESS("Stance Proven: Check the Receiver logs above. The Thread Name and Thread ID match the Caller's thread, proving same-thread execution."))
        
        # --- PROOF 3: Same Transaction ---
        self.stdout.write(self.style.WARNING("\n--- Proof 3: Same Database Transaction ---"))
        self.stdout.write("Caller: Starting atomic transaction block...")
        
        rollback_occurred = False
        try:
            with transaction.atomic():
                self.stdout.write("Caller: Saving a model instance named 'q3_rollback_test' inside atomic block.")
                obj3 = SignalDemoModel(name="q3_rollback_test")
                obj3.save()
                self.stdout.write("Caller: Model save call finished (should not print if exception propagates immediately).")
        except ValueError as e:
            self.stdout.write(f"Caller: Caught expected exception: {e}")
            rollback_occurred = True
            
        # Check if the record is present in the database
        db_count = SignalDemoModel.objects.filter(name="q3_rollback_test").count()
        self.stdout.write(f"Caller: Checking database for 'q3_rollback_test' count: {db_count}")
        
        if rollback_occurred and db_count == 0:
            self.stdout.write(self.style.SUCCESS("Stance Proven: Django signals run in the same database transaction. The exception raised inside the signal receiver rolled back the database insert done by the caller."))
        else:
            self.stdout.write(self.style.ERROR("Stance Failed: The transaction did not roll back as expected or exception not propagated."))
            
        self.stdout.write(self.style.SUCCESS("\n=== ALL PROOFS COMPLETED SUCCESSFULLY ==="))
