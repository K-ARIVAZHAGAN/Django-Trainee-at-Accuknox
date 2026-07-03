# Django Signals and Custom Python Class Solutions

This project contains solutions for two topics: **Django Signals** and a custom **Rectangle Class in Python**.

---

## Topic 1: Django Signals

### Question 1: By default, are django signals executed synchronously or asynchronously?

**Answer:** 
By default, Django signals are executed **synchronously**. When a signal is sent, the execution flow blocks, and control is transferred to the receiver (handler) functions one by one. Once all the receiver functions complete their execution, control returns to the sender (caller).

#### Code Proof:
In our app, when we save a model `SignalDemoModel` with the name `'q1_sync_test'`, it triggers the `post_save` handler which simulates a slow execution using `time.sleep(2)`. The caller prints the elapsed time before and after the save operation.

- **Sender / Caller:**
  ```python
  start_time = time.time()
  obj1 = SignalDemoModel(name="q1_sync_test")
  obj1.save()
  end_time = time.time()
  print(f"Caller: Model save completed in {end_time - start_time:.4f} seconds.")
  ```
- **Receiver:**
  ```python
  @receiver(post_save, sender=SignalDemoModel)
  def demo_post_save_handler(sender, instance, created, **kwargs):
      if instance.name == 'q1_sync_test':
          time.sleep(2)
  ```

#### Execution Output:
```text
Caller: Creating a 'q1_sync_test' instance. This will trigger the signal handler which sleeps for 2 seconds.

[Signal Receiver]
  Thread Name: MainThread
  Thread ID: 25616
  In Transaction (Atomic Block): False
  Receiver: Simulating a heavy 2-second task...
  Receiver: Heavy task completed.
[Signal Receiver End]

Caller: Model save completed in 2.0045 seconds.
Stance Proven: Django signals are executed SYNCHRONOUSLY by default (the caller was blocked for >= 2 seconds).
```

---

### Question 2: Do django signals run in the same thread as the caller?

**Answer:** 
Yes, by default, Django signals run in the **same thread** as the caller.

#### Code Proof:
We print the thread name and thread ID using Python's `threading` module inside both the caller and the receiver.

- **Sender / Caller:**
  ```python
  caller_thread_name = threading.current_thread().name
  caller_thread_id = threading.get_ident()
  print(f"Caller: Thread Name: {caller_thread_name}")
  print(f"Caller: Thread ID: {caller_thread_id}")
  ```
- **Receiver:**
  ```python
  @receiver(post_save, sender=SignalDemoModel)
  def demo_post_save_handler(sender, instance, created, **kwargs):
      print(f"  Thread Name: {threading.current_thread().name}")
      print(f"  Thread ID: {threading.get_ident()}")
  ```

#### Execution Output:
```text
Caller: Thread Name: MainThread
Caller: Thread ID: 25616

[Signal Receiver]
  Thread Name: MainThread
  Thread ID: 25616
  In Transaction (Atomic Block): False
[Signal Receiver End]
```
The thread name and ID in the caller exactly match the ones in the receiver, proving same-thread execution.

---

### Question 3: By default, do django signals run in the same database transaction as the caller?

**Answer:** 
Yes, by default, Django signals run in the **same database transaction** as the caller. If a signal is triggered during a database write inside an atomic transaction, the signal receiver is executed within that same transaction. If the signal receiver raises an exception, the entire transaction is rolled back, including the database changes made in the caller.

#### Code Proof:
We wrap the caller's database operations in a `transaction.atomic()` block. When a model with the name `'q3_rollback_test'` is saved, it triggers the signal. In the signal receiver, we verify we are in an active transaction block using `connection.in_atomic_block` and then raise a `ValueError`. The caller catches the exception and checks the database. If the record is missing, it confirms a rollback occurred.

- **Sender / Caller:**
  ```python
  try:
      with transaction.atomic():
          obj3 = SignalDemoModel(name="q3_rollback_test")
          obj3.save()
  except ValueError as e:
      print(f"Caller: Caught expected exception: {e}")
  
  # Check if the record exists in the DB
  db_count = SignalDemoModel.objects.filter(name="q3_rollback_test").count()
  print(f"Caller: Checking database for 'q3_rollback_test' count: {db_count}")
  ```
- **Receiver:**
  ```python
  @receiver(post_save, sender=SignalDemoModel)
  def demo_post_save_handler(sender, instance, created, **kwargs):
      if instance.name == 'q3_rollback_test':
          print(f"  In Transaction (Atomic Block): {connection.in_atomic_block}")
          raise ValueError("Intentional error inside receiver to force transaction rollback.")
  ```

#### Execution Output:
```text
Caller: Starting atomic transaction block...
Caller: Saving a model instance named 'q3_rollback_test' inside atomic block.

[Signal Receiver]
  Thread Name: MainThread
  Thread ID: 25616
  In Transaction (Atomic Block): True
  Receiver: Raising ValueError to test transaction rollback.
Caller: Caught expected exception: Intentional error inside receiver to force transaction rollback.
Caller: Checking database for 'q3_rollback_test' count: 0
Stance Proven: Django signals run in the same database transaction. The exception raised inside the signal receiver rolled back the database insert done by the caller.
```

---

## Topic 2: Custom Classes in Python

We implemented a `Rectangle` class that requires initialization with integer parameters `length` and `width`. The class supports iteration, yielding the length first followed by the width.

### Implementation:
```python
class Rectangle:
    """
    A class representing a rectangle that is iterable.
    When iterated, it yields the length followed by the width in dict format.
    """
    def __init__(self, length: int, width: int):
        if not isinstance(length, int) or not isinstance(width, int):
            raise TypeError("Both length and width must be integers.")
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}
```

### Execution Output:
```text
=== Custom Rectangle Class Demo ===
Initialized Rectangle with length=15, width=8

Iterating over the Rectangle instance:
  Yielded: {'length': 15}
  Yielded: {'width': 8}

Verification Passed Successfully!
```

---

## How to Run the Solutions

Ensure you are in the workspace root directory.

### 1. Django Signals Proofs
Run database migrations and then trigger the custom management command:
```bash
# Run migrations to set up the database
python manage.py migrate

# Run the signals proof management command
python manage.py run_proofs
```

### 2. Custom Rectangle Class
Run the standalone Python script containing the class and its verification tests:
```bash
python rectangle.py
```

### 3. Push to GitHub Instructions
Since Git terminal access was not enabled for the assistant sandbox, you can execute the following commands in your local terminal (from the project root folder `c:\Users\ariva\Downloads\Django Trainee at Accuknox`) to push the codebase to your GitHub repository:

```bash
# 1. Initialize local repository
git init

# 2. Stage all project files (will respect the created .gitignore)
git add .

# 3. Create initial commit
git commit -m "Initial commit of Django signals and Rectangle class solutions"

# 4. Rename default branch to main (if not already main)
git branch -M main

# 5. Add your remote GitHub repository URL
git remote add origin https://github.com/K-ARIVAZHAGAN/Django-Trainee-at-Accuknox.git

# 6. Push code to your repository
git push -u origin main
```

