
# Import the add function so the test can use it
from calculator import add
from calculator import multiply

def test_add():
   # Check that it adds two positive integers
   assert add(1,2) == 3

   # Check that it adds zero
   assert add(5,0) == 5

   # Check that it adds two negative integers
   assert add(-1,-2) == -3

def test_multiply():
   # Check that it multiplies two positive integers
   assert multiply(1,2) == 2

   # Check that it multiplies zero
   assert multiply(5,0) == 0

   # Check that it multiplies two negative integers
   assert multiply(-1,-2) == 2

   # Check that it multiplies one negative integer
   assert multiply(-1,2) == -2

   # could check squaring

   # could check multiplying by 1
def test_subtract():
    assert subtract(5, 3) == 2
