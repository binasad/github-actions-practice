import os
#this is python file 

def get_greeting(name: str = "World") -> str:
    """Return a formatted greeting message."""
    env = os.getenv("APP_ENV", "development")
    return f"Hello, {name}! Running in {env} mode."


def calculate_total(prices: list[float]) -> float:
    """Calculate the sum of a list of prices."""
    return round(sum(prices), 2)


if __name__ == "__main__":
    sample_prices = [19.99, 5.50, 3.25]
    print(get_greeting("Developer"))
    print(f"Total: ${calculate_total(sample_prices)}")
