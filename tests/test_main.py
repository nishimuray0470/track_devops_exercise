from src.main import add
import pytest

def test_add():
  assert add(0, 0) == 0
  assert add(10, 0) == 10
  assert add(-1, 0) == -2
  assert add(11, 0) == -2
  assert add("a", 1) == -1
  assert add(None, 1) == -1
  assert add([], 1) == -1
  assert add({}, 1) == -1
