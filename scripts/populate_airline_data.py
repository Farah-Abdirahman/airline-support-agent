"""
Populate DynamoDB airline tables with sample data for testing.
Run: python scripts/populate_airline_data.py
"""
import boto3
from datetime import datetime, timedelta
import uuid

dynamodb = boto3.resource("dynamodb")

# Sample flights
def create_flights():
    table = dynamodb.Table("CustomerSupportStackInfra-FlightTable-153NOS4JDYQU1")  # type: ignore
    flights = [
        {
            "flight_id": "FL100",
            "status": "canceled",
            "scheduled_time": "2025-09-10T08:00:00",
            "origin": "JFK",
            "destination": "LAX",
            "disruption_reason": "Labor dispute"
        },
        {
            "flight_id": "FL101",
            "status": "on time",
            "scheduled_time": "2025-09-10T09:00:00",
            "origin": "JFK",
            "destination": "ORD",
            "disruption_reason": ""
        },
        {
            "flight_id": "FL102",
            "status": "delayed",
            "scheduled_time": "2025-09-10T10:00:00",
            "origin": "LAX",
            "destination": "JFK",
            "disruption_reason": "Weather"
        }
    ]
    for flight in flights:
        table.put_item(Item=flight)
    print(f"Inserted {len(flights)} flights.")

# Sample bookings
def create_bookings():
    table = dynamodb.Table("CustomerSupportStackInfra-BookingTable-12R8BUISAX5FX")  # type: ignore
    bookings = [
        {
            "booking_id": "BOOK100",
            "customer_id": "CUST100",
            "flight_id": "FL100",
            "status": "canceled",
            "refund_status": "pending",
            "rebooking_status": "pending"
        },
        {
            "booking_id": "BOOK101",
            "customer_id": "CUST101",
            "flight_id": "FL101",
            "status": "confirmed",
            "refund_status": "not_applicable",
            "rebooking_status": "not_applicable"
        }
    ]
    for booking in bookings:
        table.put_item(Item=booking)
    print(f"Inserted {len(bookings)} bookings.")

# Sample claims
def create_claims():
    table = dynamodb.Table("CustomerSupportStackInfra-ClaimTable-D1HAP7W8MYRN")  # type: ignore
    claims = [
        {
            "claim_id": "CLAIM100",
            "customer_id": "CUST100",
            "booking_id": "BOOK100",
            "claim_type": "compensation",
            "status": "submitted"
        }
    ]
    for claim in claims:
        table.put_item(Item=claim)
    print(f"Inserted {len(claims)} claims.")

if __name__ == "__main__":
    create_flights()
    create_bookings()
    create_claims()
    print("Sample airline data population complete.")
