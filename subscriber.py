import json
import redis

from config import REDIS_HOST, REDIS_PORT, CHANNEL
from email_service import send_email

redis_client = redis.Redis(
    host=REDIS_HOST,
    port=REDIS_PORT,
    decode_responses=True
)

pubsub = redis_client.pubsub()

pubsub.subscribe(CHANNEL)

print("Notification Service Started...")
print("Listening for events...\n")

for message in pubsub.listen():

    if message["type"] != "message":
        continue

    event = json.loads(message["data"])

    print(event)

    event_type = event["event"]

    email = event["email"]

    order_id = event["orderId"]

    if event_type == "ORDER_CREATED":

        send_email(
            email,
            "Order Created Successfully",
            f"""
Hello,

Your order has been placed successfully.

Order ID : {order_id}

Thank you for ordering with us.

Food Delivery Team
"""
        )

    elif event_type == "ORDER_ACCEPTED":

        send_email(
            email,
            "Restaurant Accepted Your Order",
            f"""
Hello,

Great news!

Your Order #{order_id} has been accepted by the restaurant.

The restaurant has started preparing your food.

Thank you.
"""
        )

    elif event_type == "OUT_FOR_DELIVERY":

        send_email(
            email,
            "Order Out For Delivery",
            f"""
Hello,

Your order #{order_id} is now out for delivery.

Your delivery partner is on the way.

Enjoy your meal.
"""
        )

    elif event_type == "ORDER_DELIVERED":

        send_email(
            email,
            "Order Delivered",
            f"""
Hello,

Your order #{order_id} has been delivered.

We hope you enjoy your meal.

Thank you for choosing us.
"""
        )

    elif event_type == "PAYMENT_SUCCESS":

        send_email(
            email,
            "Payment Successful",
            f"""
Hello,

Payment for Order #{order_id} has been received successfully.

Thank you.
"""
        )

    elif event_type == "PAYMENT_FAILED":

        send_email(
            email,
            "Payment Failed",
            f"""
Hello,

Unfortunately, payment for Order #{order_id} failed.

Please try again.

Thank you.
"""
        )