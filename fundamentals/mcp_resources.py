
import json
import sqlite3

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("MCP Resources Examples")


@mcp.resource("config://server")
def get_server_config() -> str:
    config = {
        "server_name": "MCP Resources Examples",
        "version": "1.0.0",
        "environment": "development",
        "database": "SQLite"
    }

    return json.dumps(config, indent=4)


@mcp.resource("user://{user_id}/profile")
def get_user_profile(user_id: str) -> str:
    users = {
        "101": {
            "name": "John",
            "role": "Developer",
            "department": "Engineering"
        },
        "102": {
            "name": "Sarah",
            "role": "Analyst",
            "department": "Marketing"
        }
    }

    user = users.get(user_id)

    if user is None:
        return json.dumps({
            "error": "User not found",
            "user_id": user_id
        })

    return json.dumps(user, indent=4)


def initialize_database():
    with sqlite3.connect("mcp_resources.db") as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                category TEXT NOT NULL
            )
        """)

        connection.executemany("""
            INSERT OR IGNORE INTO products
            (id, name, price, category)
            VALUES (?, ?, ?, ?)
        """, [
            (1, "Laptop", 850, "Electronics"),
            (2, "Smartphone", 600, "Electronics"),
            (3, "Desk Chair", 180, "Furniture")
        ])


@mcp.resource("database://products")
def get_all_products() -> str:
    with sqlite3.connect("mcp_resources.db") as connection:
        connection.row_factory = sqlite3.Row

        cursor = connection.execute("""
            SELECT id, name, price, category
            FROM products
            ORDER BY id
        """)

        products = [dict(row) for row in cursor.fetchall()]

    return json.dumps(products, indent=4)


@mcp.resource("database://products/{product_id}")
def get_product(product_id: int) -> str:
    with sqlite3.connect("mcp_resources.db") as connection:
        connection.row_factory = sqlite3.Row

        cursor = connection.execute(
            """
            SELECT id, name, price, category
            FROM products
            WHERE id = ?
            """,
            (product_id,)
        )

        product = cursor.fetchone()

    if product is None:
        return json.dumps({
            "error": "Product not found",
            "product_id": product_id
        })

    return json.dumps(dict(product), indent=4)


if __name__ == "__main__":
    initialize_database()
    mcp.run(transport="stdio")
