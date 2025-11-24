#!/usr/bin/env python3
"""
Script to query pending orders within the last 7 days
and log reminders to /tmp/order_reminders_log.txt
"""

import datetime
from gql import gql, Client
from gql.transport.requests import RequestsHTTPTransport

LOG_FILE = "/tmp/order_reminders_log.txt"

def main():
    # Set up GraphQL client
    transport = RequestsHTTPTransport(
        url="http://localhost:8000/graphql",
        verify=False,
        retries=3,
    )
    client = Client(transport=transport, fetch_schema_from_transport=True)

    # Define the GraphQL query
    query = gql("""
        query {
            orders {
                id
                customer {
                    email
                }
                orderDate
                status
            }
        }
    """)

    # Execute query
    result = client.execute(query)

    # Get today's and 7 days ago timestamps
    today = datetime.datetime.now(datetime.timezone.utc)
    one_week_ago = today - datetime.timedelta(days=7)

    # Filter pending orders within the last week
    pending_orders = [
        order for order in result["orders"]
        if order["status"].lower() == "pending" and
        datetime.datetime.fromisoformat(order["orderDate"]) >= one_week_ago
    ]

    # Log results
    with open(LOG_FILE, "a") as log:
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        for order in pending_orders:
            log.write(f"{timestamp} - Order ID: {order['id']}, Customer: {order['customer']['email']}\n")

    print("Order reminders processed!")


if __name__ == "__main__":
    main()
