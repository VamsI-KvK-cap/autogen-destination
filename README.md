import sys
import os

def example_function(arg1, arg2):
    print("Argument 1: {}".format(arg1))
    print("Argument 2: {}".format(arg2))

if __name__ == "__main__":
    example_function(sys.argv[1], sys.argv[2])