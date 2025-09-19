import boto3
import json
from datetime import datetime
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
ssm_client = boto3.client("ssm")

def check_flight_status(flight_id: str) -> str:
    """Check flight status and disruption information"""
    try:
        flight_table = ssm_client.get_parameter(
            Name="/app/customersupport/dynamodb/flight_table_name", WithDecryption=False
        )
        table_name = flight_table["Parameter"]["Value"]
        table = dynamodb.Table(table_name)
        
        response = table.get_item(Key={"flight_id": flight_id})
        
        if "Item" not in response:
            return f"❌ Flight {flight_id} not found"
        
        item = response["Item"]
        status = item.get("status", "Unknown")
        origin = item.get("origin", "Unknown")
        destination = item.get("destination", "Unknown")
        scheduled_time = item.get("scheduled_time", "Unknown")
        disruption_reason = item.get("disruption_reason", "")
        
        result = [
            f"✈️ Flight {flight_id} Status",
            f"📍 Route: {origin} → {destination}",
            f"🕐 Scheduled: {scheduled_time}",
            f"📊 Status: {status}"
        ]
        
        if disruption_reason:
            result.append(f"⚠️ Disruption: {disruption_reason}")
            
        return "\n".join(result)
        
    except Exception as e:
        raise Exception(f"Failed to check flight status: {str(e)}")