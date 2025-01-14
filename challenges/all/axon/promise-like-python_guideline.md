# Implementing a Promise in Python

This document provides a step-by-step guide to implementing a `Promise`-like abstraction in Python. It includes detailed requirements, instructions, pseudocode, and the complete code implementation, along with explanations for each part.

## **Requirement**

The goal is to implement a simplified `Promise` in Python that mimics the behavior of JavaScript's `Promise`. This implementation should include:

1. **Basic Functionalities**:
   - A `Promise` constructor that accepts an `executor` function.
   - `then` method for chaining success handlers.
   - `catch` method for handling errors.

2. **Static Methods**:
   - `resolve`: Instantly resolves a promise.
   - `reject`: Instantly rejects a promise.
   - `all`: Resolves when all promises resolve or rejects if any promise rejects.
   - `race`: Resolves or rejects as soon as one promise settles.

3. **Threading**:
   - Use Python’s `threading` module to simulate asynchronous execution.

## **Instruction Steps**

### Step 1: Define the `Promise` Class
- Initialize the state of the promise (`PENDING`, `FULFILLED`, or `REJECTED`).
- Store the result or error value.
- Use a list to keep track of handlers for `then` and `catch`.

### Step 2: Implement the `resolve` and `reject` Functions
- Change the state to `FULFILLED` or `REJECTED`.
- Set the result or error value.
- Execute all stored handlers.

### Step 3: Implement the `then` Method
- Attach a handler that processes the fulfillment value.
- Return a new `Promise` for chaining.

### Step 4: Implement the `catch` Method
- Attach a handler to process rejection.
- Return a new `Promise` for chaining.

### Step 5: Add Static Methods
- Implement `resolve`, `reject`, `all`, and `race` methods for common promise operations.

## **Pseudocode**

```
class Promise:
    initialize state as "PENDING"
    initialize result as None
    initialize handlers as empty list

    define constructor with executor(resolve, reject):
        try:
            executor(resolve, reject)
        except Exception as e:
            reject(e)

    define resolve(value):
        if state is not PENDING:
            return
        state = FULFILLED
        result = value
        execute all handlers

    define reject(error):
        if state is not PENDING:
            return
        state = REJECTED
        result = error
        execute all handlers

    define then(on_fulfilled):
        create a new promise
        add on_fulfilled handler to the list
        return the new promise

    define catch(on_rejected):
        create a new promise
        add on_rejected handler to the list
        return the new promise

    define static resolve(value):
        return a resolved promise

    define static reject(error):
        return a rejected promise

    define static all(promises):
        create a new promise
        resolve if all promises are fulfilled
        reject if any promise is rejected

    define static race(promises):
        create a new promise
        resolve/reject as soon as one promise settles
```

## **Code Implementation**

```python
import threading

class Promise:
    def __init__(self, executor):
        self._state = "PENDING"  # Possible states: PENDING, FULFILLED, REJECTED
        self._result = None      # Stores the resolved value or error
        self._handlers = []      # Handlers for then/catch
        self._lock = threading.Lock()

        # Executor function takes resolve and reject
        def resolve(value):
            self._settle("FULFILLED", value)

        def reject(error):
            self._settle("REJECTED", error)

        try:
            executor(resolve, reject)
        except Exception as e:
            reject(e)

    def _settle(self, state, value):
        with self._lock:
            if self._state != "PENDING":
                return
            self._state = state
            self._result = value

        # Execute all handlers
        for handler in self._handlers:
            self._handle(handler)

    def _handle(self, handler):
        if self._state == "PENDING":
            self._handlers.append(handler)
            return

        try:
            if self._state == "FULFILLED" and handler["on_fulfilled"]:
                handler["resolve"](handler["on_fulfilled"](self._result))
            elif self._state == "REJECTED" and handler["on_rejected"]:
                handler["reject"](handler["on_rejected"](self._result))
        except Exception as e:
            handler["reject"](e)

    def then(self, on_fulfilled=None, on_rejected=None):
        def wrapper(resolve, reject):
            self._handle({
                "on_fulfilled": on_fulfilled,
                "on_rejected": on_rejected,
                "resolve": resolve,
                "reject": reject
            })

        return Promise(wrapper)

    def catch(self, on_rejected):
        return self.then(None, on_rejected)

    @staticmethod
    def resolve(value):
        return Promise(lambda resolve, _: resolve(value))

    @staticmethod
    def reject(error):
        return Promise(lambda _, reject: reject(error))

    @staticmethod
    def all(promises):
        return Promise(lambda resolve, reject: threading.Thread(target=lambda: (
            resolve([p._result for p in promises]) if all(p._state == "FULFILLED" for p in promises) else reject(
                [p._result for p in promises if p._state == "REJECTED"][0])
        )).start())

    @staticmethod
    def race(promises):
        return Promise(lambda resolve, reject: threading.Thread(target=lambda: (
            next(resolve(p._result) for p in promises if p._state == "FULFILLED"),
            next(reject(p._result) for p in promises if p._state == "REJECTED")
        )).start())

# Example Usage
if __name__ == "__main__":
    def async_task(resolve, reject):
        import time
        time.sleep(1)
        resolve("Task complete!")

    p = Promise(async_task)

    p.then(lambda result: f"Result: {result}") \
     .then(lambda result: print(result)) \
     .catch(lambda error: print(f"Error: {error}"))
```

## **Explanation of the Code**

### 1. **Initialization**
- The constructor initializes the state, result, and handler list.
- It immediately executes the `executor` function, catching any exceptions to handle rejections.

### 2. **State Management**
- `_settle` sets the promise's state to `FULFILLED` or `REJECTED` and triggers handlers.
- Handlers are executed immediately if the state is already settled.

### 3. **`then` Method**
- Attaches success and error handlers for chaining.
- Returns a new `Promise` for chaining additional operations.

### 4. **Static Methods**
- `resolve`: Creates an already-fulfilled promise.
- `reject`: Creates an already-rejected promise.
- `all`: Resolves when all promises resolve or rejects if any promise rejects.
- `race`: Resolves or rejects as soon as the first promise settles.

### 5. **Example Usage**
- Simulates an asynchronous task with `time.sleep`.
- Demonstrates chaining with `then` and error handling with `catch`.

## **Output**

```plaintext
Result: Task complete!

