import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
ssm_client = boto3.client("ssm")

def process_refund(booking_id: str, customer_id: str) -> str:
    """Process refund for canceled flights"""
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
        if item.get("status") != "canceled":
            return "❌ Refund only available for canceled flights"
        
        if not item.get("refund_eligible", False):
            return "❌ This booking is not eligible for refund"
        
        table.update_item(
            Key={"booking_id": booking_id},
            UpdateExpression="SET refund_status = :r",
            ExpressionAttributeValues={":r": "processed"}
        )
        
        return f"✅ Refund processed for booking {booking_id}. Funds will be returned within 5-7 business days."
        
    except Exception as e:
        raise Exception(f"Failed to process refund: {str(e)}")