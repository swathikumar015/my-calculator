"""Command-line interface for the calculator tool."""

import sys
import click
from src.calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    square_root,
)


@click.command()
@click.argument("operation")
@click.argument("num1", type=float)
@click.argument("num2", type=float, required=False)
def calculate(operation, num1, num2=None):
    """Simple calculator CLI."""
    try:
        # Validate operands for operations that need two numbers
        if (
            operation in {"add", "subtract", "multiply", "divide", "power"}
            and num2 is None
        ):
            click.echo(f"Error: Missing second operand for '{operation}'")
            sys.exit(1)

        # Perform the requested operation
        if operation == "add":
            result = add(num1, num2)
        elif operation == "subtract":
            result = subtract(num1, num2)
        elif operation == "multiply":
            result = multiply(num1, num2)
        elif operation == "divide":
            result = divide(num1, num2)
        elif operation == "power":
            result = power(num1, num2)
        elif operation in {"square_root", "sqrt"}:
            result = square_root(num1)
        else:
            click.echo(f"Unknown operation: {operation}")
            sys.exit(1)

        # Format and display result
        if result == int(result):
            click.echo(int(result))
        else:
            click.echo(f"{result:.2f}")

    except ValueError as e:
        click.echo(f"Error: {e}")
        sys.exit(1)
    except Exception as e:  # pylint: disable=broad-exception-caught
        click.echo(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    calculate()  # pylint: disable=no-value-for-parameter
