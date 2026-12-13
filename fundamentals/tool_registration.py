
"""
MCP Tool Registration and Schema Definition
--------------------------------------------
Demonstrates:
- MCP tool registration
- Pydantic input schemas
- Field validation
- Structured outputs
- Tool descriptions

Run:
    python fundamentals/tool_registration.py
"""

from pydantic import BaseModel, Field
from mcp.server.fastmcp import FastMCP


# Initialize MCP server
mcp = FastMCP("Tool Registration Examples")


# Define input schema
class CustomerInput(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100,
        description="Customer's full name"
    )

    email: str = Field(
        description="Customer's email address"
    )

    age: int = Field(
        ge=18,
        le=120,
        description="Customer's age"
    )


# Tool 1: Customer registration
@mcp.tool()
def register_customer(customer: CustomerInput) -> dict:
    """
    Register a customer using validated input data.

    Returns customer information and registration status.
    """

    return {
        "status": "success",
        "customer": customer.model_dump(),
        "message": f"Customer {customer.name} registered."
    }


# Tool 2: Product information
@mcp.tool()
def get_product_info(
    product_id: int = Field(gt=0, description="Unique product ID")
) -> dict:
    """
    Retrieve information about a product using its ID.
    """

    products = {
        1: {"name": "Laptop", "price": 850},
        2: {"name": "Smartphone", "price": 600},
        3: {"name": "Headphones", "price": 120}
    }

    product = products.get(product_id)

    if product is None:
        raise ValueError("Product not found.")

    return {
        "product_id": product_id,
        **product
    }


# Tool 3: Calculate discount
@mcp.tool()
def calculate_discount(
    price: float = Field(gt=0),
    discount_percentage: float = Field(ge=0, le=100)
) -> dict:
    """
    Calculate the final price after applying a discount.
    """

    discount_amount = price * discount_percentage / 100

    return {
        "original_price": price,
        "discount_percentage": discount_percentage,
        "discount_amount": round(discount_amount, 2),
        "final_price": round(price - discount_amount, 2)
    }


# Start server
if __name__ == "__main__":
    mcp.run(transport="stdio")
