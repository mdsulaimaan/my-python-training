#simple interest calculation with default arguments
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

# Example usage
principal =int(input())
rate = int(input())
time = int(input())

print("Simple Interest:", simple_interest(principal, rate, time))