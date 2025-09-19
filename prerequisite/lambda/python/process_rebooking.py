import boto3
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
ssm_client = boto3.client("ssm")

def process_rebooking(booking_id: str, customer_id: str, new_flight_id: str) -> str:
    """Rebook customer to new flight"""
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
            return "❌ Rebooking only available for canceled flights"
        
        table.update_item(
            Key={"booking_id": booking_id},
            UpdateExpression="SET flight_id = :f, rebooking_status = :r, #status = :s",
            ExpressionAttributeNames={"#status": "status"},
            ExpressionAttributeValues={
                ":f": new_flight_id, 
                ":r": "processed",
                ":s": "rebooked"
            }
        )
        
        return f"✅ Successfully rebooked to flight {new_flight_id}. New boarding pass will be sent via email."
        
    except Exception as e:
        raise Exception(f"Failed to process rebooking: {str(e)}")