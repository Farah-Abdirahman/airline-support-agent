import boto3
import json
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
ssm_client = boto3.client("ssm")

def lookup_booking(booking_id: str) -> str:
    """Look up booking details and eligibility"""
    try:
        booking_table = ssm_client.get_parameter(
            Name="/app/customersupport/dynamodb/booking_table_name", WithDecryption=False
        )
        table_name = booking_table["Parameter"]["Value"]
        table = dynamodb.Table(table_name)
        
        response = table.get_item(Key={"booking_id": booking_id})
        
        if "Item" not in response:
            return f"❌ Booking {booking_id} not found"
        
        item = response["Item"]
        customer_name = item.get("customer_name", "Unknown")
        flight_id = item.get("flight_id", "Unknown")
        status = item.get("status", "Unknown")
        fare_type = item.get("fare_type", "Unknown")
        refund_eligible = item.get("refund_eligible", False)
        
        result = [
            f"🎫 Booking {booking_id}",
            f"👤 Passenger: {customer_name}",
            f"✈️ Flight: {flight_id}",
            f"📊 Status: {status}",
            f"💳 Fare Type: {fare_type}",
            f"💰 Refund Eligible: {'Yes' if refund_eligible else 'No'}"
        ]
        
        return "\n".join(result)
        
    except Exception as e:
        raise Exception(f"Failed to lookup booking: {str(e)}")