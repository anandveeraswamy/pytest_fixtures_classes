# Structuring Tests with Fixtures and Classes in Pytest

## Learning Outcomes

By the end of this lesson, you will be able to:

- **Understand how to test class behaviour using unit tests.**
- **Learn how setup and teardown methods help organise tests.**
- **Recognise how to test normal behaviour like `push`, `pop`, and `peek`.**
- **Understand how to test error conditions using `pytest.raises`.**
- **See how skipped tests help plan future features.**

---

## 1. Introduction

When writing tests in Pytest, you can use fixtures, classes, and lifecycle hooks to structure your test suite cleanly. This is especially useful when testing a class such as a `Stack`, where each test requires a consistent setup.

Fixtures help you **reuse setup code**, reduce duplication, and improve maintainability. Class-based tests allow grouping related tests together.

---

## 2. Using Class-Based Tests in Pytest

Pytest allows tests to be organised into classes without requiring `unittest.TestCase`.

Class-based tests help:

- Group logically related tests  
- Share setup and teardown logic  
- Improve readability  

---

## 3. Setup and Teardown with `setup_method` and `teardown_method`

```python
def setup_method(self):
    ...

def teardown_method(self):
    ...
```

- `setup_method` runs **before each test**, ensuring every test has a clean state  
- `teardown_method` runs **after each test**, helping reset or clean up state  

This isolation prevents cross‑test contamination.

---

## 4. Testing Typical Behaviour: push, pop, peek

Example:

```python
def test_push(self):
    self.stack.push(10)
    assert self.stack.peek() == 10
```

These tests verify:

- Items are correctly added  
- Items are correctly removed  
- The top value is viewable without removal  

---

## 5. Testing Error Conditions with `pytest.raises`

Example:

```python
with pytest.raises(IndexError):
    self.stack.pop()
```

This checks that your class handles incorrect usage safely and predictably.

---

## 6. Using Skipped Tests for Future Features or for a TDD Style Development

Pytest allows marking tests as skipped:

```python
import pytest

@pytest.mark.skip(reason="Feature planned for next iteration")
def test_stack_capacity_limit():
    ...
```

Skipped tests:

- Act as placeholders for future features  
- Make your development roadmap visible  
- Remind you of unfinished or upcoming functionality  
- Support a TDD workflow: **unskip a test (RED), implement the functionality (GREEN), then refactor (REFACTOR)**  

Please follow the TDD workflow in your teams or individually

---

## 7. Summary

Using fixtures, class-based organisation, setup/teardown, `pytest.raises`, and skipped tests allows you to build a clean, maintainable, expressive test suite.

These techniques support robust behaviour testing and enable structured TDD workflows.
