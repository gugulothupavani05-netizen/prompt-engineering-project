
customer_name = "John"
order_id = "12345"
status = "Shipped"

prompt = f"""
You are an AI customer support agent.

Customer Name: {customer_name}
Order ID: {order_id}
Order Status: {status}

Question:
Where is my order?

Instructions:
- Be polite.
- Use the order details provided.
- Give a concise answer.
"""

print(prompt)