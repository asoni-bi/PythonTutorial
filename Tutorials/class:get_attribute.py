class Example:
    def __init__(self):
        self.value = 42

    def method(self):
        return "Hello, World!"


# Create an instance of the Example class
example_instance = Example()

# Use getattr() to get the value of the 'value' attribute
value_attribute = getattr(example_instance, 'value')
print("Value attribute:", value_attribute)

# Use getattr() to get the method object of the 'method' attribute
method_attribute = getattr(example_instance, 'method')
print("Method attribute:", method_attribute)

# Now, we can call the method using the obtained method object
result = method_attribute()
print("Result of calling the method:", result)
