from unittest.mock import Mock
from helpers import assert_expect

mock = Mock()
mock("hello")
assert_expect(mock.call_args_list, "hello", "world")
print("Test passed")
