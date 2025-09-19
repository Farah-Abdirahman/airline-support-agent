"""
Airline customer service tools for agent: flight status, booking lookup, refund, rebooking, claim.
"""
import boto3
from typing import Dict, Any

# DynamoDB table names (should be set via environment or SSM in production)
BOOKING_TABLE = "BookingTable"
FLIGHT_TABLE = "FlightTable"
CLAIM_TABLE = "ClaimTable"

def check_flight_status(flight_id: str) -> Dict[str, Any]:
    """Return flight status and disruption info."""
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("CustomerSupportStackInfra-FlightTable-153NOS4JDYQU1")  # type: ignore
    resp = table.get_item(Key={"flight_id": flight_id})
    item = resp.get("Item")
    if not item:
        return {"error": "Flight not found."}
    return {
        "flight_id": item["flight_id"],
        "status": item["status"],
        "scheduled_time": item.get("scheduled_time"),
        "origin": item.get("origin"),
        "destination": item.get("destination"),
        "disruption_reason": item.get("disruption_reason"),
    }

def lookup_booking(booking_id: str) -> Dict[str, Any]:
    """Return booking details and eligibility."""
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("CustomerSupportStackInfra-BookingTable-12R8BUISAX5FX")  # type: ignore
    resp = table.get_item(Key={"booking_id": booking_id})
    item = resp.get("Item")
    if not item:
        return {"error": "Booking not found."}
    return item

def process_refund(booking_id: str, customer_id: str) -> Dict[str, Any]:
    """Process refund for canceled flight."""
    # In production, call Lambda or business logic
    # Here, just update status in DynamoDB
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("CustomerSupportStackInfra-BookingTable-12R8BUISAX5FX")  # type: ignore
    resp = table.get_item(Key={"booking_id": booking_id})
    item = resp.get("Item")
    if not item:
        return {"error": "Booking not found."}
    if item.get("status") != "canceled":
        return {"error": "Refund only available for canceled flights."}
    table.update_item(
        Key={"booking_id": booking_id},
        UpdateExpression="SET refund_status = :r",
        ExpressionAttributeValues={":r": "processed"},
    )
    return {"booking_id": booking_id, "refund_status": "processed"}

def process_rebooking(booking_id: str, customer_id: str, new_flight_id: str) -> Dict[str, Any]:
    """Rebook customer to a new flight."""
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("CustomerSupportStackInfra-BookingTable-12R8BUISAX5FX")  # type: ignore
    resp = table.get_item(Key={"booking_id": booking_id})
    item = resp.get("Item")
    if not item:
        return {"error": "Booking not found."}
    if item.get("status") != "canceled":
        return {"error": "Rebooking only available for canceled flights."}
    table.update_item(
        Key={"booking_id": booking_id},
        UpdateExpression="SET flight_id = :f, rebooking_status = :r",
        ExpressionAttributeValues={":f": new_flight_id, ":r": "processed"},
    )
    return {"booking_id": booking_id, "rebooking_status": "processed", "new_flight_id": new_flight_id}

def process_claim(claim_id: str, customer_id: str, booking_id: str, claim_type: str) -> Dict[str, Any]:
    """Process compensation/reimbursement claim."""
    dynamodb = boto3.resource("dynamodb")
    table = dynamodb.Table("CustomerSupportStackInfra-ClaimTable-D1HAP7W8MYRN")  # type: ignore
    table.put_item(Item={
        "claim_id": claim_id,
        "customer_id": customer_id,
        "booking_id": booking_id,
        "claim_type": claim_type,
        "status": "submitted",
    })
    return {"claim_id": claim_id, "status": "submitted"}
