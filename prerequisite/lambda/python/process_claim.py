import boto3
from datetime import datetime
from botocore.exceptions import ClientError

dynamodb = boto3.resource("dynamodb")
ssm_client = boto3.client("ssm")

def process_claim(claim_id: str, customer_id: str, booking_id: str, claim_type: str) -> str:
    """Submit compensation claim"""
    try:
        claim_table = ssm_client.get_parameter(
            Name="/app/customersupport/dynamodb/claim_table_name", WithDecryption=False
        )
        table_name = claim_table["Parameter"]["Value"]
        table = dynamodb.Table(table_name)
        
        table.put_item(Item={
            "claim_id": claim_id,
            "customer_id": customer_id,
            "booking_id": booking_id,
            "claim_type": claim_type,
            "status": "submitted",
            "submission_date": datetime.now().isoformat()
        })
        
        compensation_amounts = {
            "delay": "$200-600 depending on delay duration",
            "cancellation": "$400-800 depending on distance",
            "baggage": "Up to $1,500 for lost baggage",
            "denied_boarding": "$400-1,350 depending on delay"
        }
        
        amount = compensation_amounts.get(claim_type, "Amount varies")
        
        return f"✅ Claim {claim_id} submitted successfully\n📋 Type: {claim_type}\n💰 Potential compensation: {amount}\n⏱️ Processing time: 7-14 business days"
        
    except Exception as e:
        raise Exception(f"Failed to process claim: {str(e)}")