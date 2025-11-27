import Pyro4
import sys

@Pyro4.expose
class TestClass:
	def test_method(*args):
		print("print from python")
		sys.stdout.write("print from python")
		print(type(args[0]))
		return tuple(["hcp, brand, month"])

test = TestClass()
returnval = test.test_method("arg1")
print(returnval[0])
