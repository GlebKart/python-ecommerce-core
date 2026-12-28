# Python E-Commerce Core

A Python project implementing the core business logic of a simple e-commerce system.

## About

This project is being developed as a learning project to practice Python, object-oriented programming, software design and automated testing.

## Features

### Product
- Product information management
- Price and discount handling
- Stock management
- Input validation

### Shopping Cart
- Add products to the cart
- Remove products from the cart
- Calculate the total price with discounts
- Clear the cart

## Project Structure

```text
python-ecommerce-core/
├── src/
│   └── ecommerce/
│       ├── __init__.py
│       ├── products.py
│       └── cart.py
├── tests/
│   ├── test_products.py
│   └── test_cart.py
├── .gitignore
├── pyproject.toml
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/GlebKart/python-ecommerce-core.git
cd python-ecommerce-core
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Install pytest:

```bash
pip install -e ".[dev]"
```

## Running Tests

Run all tests:

```bash
pytest -v
```

## Technologies

- Python
- Pytest
- Object-Oriented Programming
- Git and GitHub

## Project Status

The project is under development. New business logic and features will be added progressively.
