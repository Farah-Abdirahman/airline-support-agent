from check_flight_status import check_flight_status
from lookup_booking import lookup_booking
from process_refund import process_refund
from process_rebooking import process_rebooking
from process_claim import process_claim


def get_named_parameter(event, name):
    return event.get(name)


def lambda_handler(event, context):
    extended_tool_name = context.client_context.custom["bedrockAgentCoreToolName"]
    resource = extended_tool_name.split("___")[1]

    if resource == "check_flight_status":
        flight_id = get_named_parameter(event, "flight_id")
        if not flight_id:
            return {"statusCode": 400, "body": "❌ Please provide flight_id"}
        
        try:
            result = check_flight_status(flight_id)
            return {"statusCode": 200, "body": f"✈️ Flight Status: {result}"}
        except Exception as e:
            return {"statusCode": 400, "body": f"❌ {e}"}

    elif resource == "lookup_booking":
        booking_id = get_named_parameter(event, "booking_id")
        if not booking_id:
            return {"statusCode": 400, "body": "❌ Please provide booking_id"}
        
        try:
            result = lookup_booking(booking_id)
            return {"statusCode": 200, "body": f"🎫 Booking Details: {result}"}
        except Exception as e:
            return {"statusCode": 400, "body": f"❌ {e}"}

    elif resource == "process_refund":
        booking_id = get_named_parameter(event, "booking_id")
        customer_id = get_named_parameter(event, "customer_id")
        if not booking_id or not customer_id:
            return {"statusCode": 400, "body": "❌ Please provide booking_id and customer_id"}
        
        try:
            result = process_refund(booking_id, customer_id)
            return {"statusCode": 200, "body": f"💰 Refund Status: {result}"}
        except Exception as e:
            return {"statusCode": 400, "body": f"❌ {e}"}

    elif resource == "process_rebooking":
        booking_id = get_named_parameter(event, "booking_id")
        customer_id = get_named_parameter(event, "customer_id")
        new_flight_id = get_named_parameter(event, "new_flight_id")
        if not all([booking_id, customer_id, new_flight_id]):
            return {"statusCode": 400, "body": "❌ Please provide booking_id, customer_id, and new_flight_id"}
        
        try:
            result = process_rebooking(booking_id, customer_id, new_flight_id)
            return {"statusCode": 200, "body": f"🔄 Rebooking Status: {result}"}
        except Exception as e:
            return {"statusCode": 400, "body": f"❌ {e}"}

    elif resource == "process_claim":
        claim_id = get_named_parameter(event, "claim_id")
        customer_id = get_named_parameter(event, "customer_id")
        booking_id = get_named_parameter(event, "booking_id")
        claim_type = get_named_parameter(event, "claim_type")
        if not all([claim_id, customer_id, booking_id, claim_type]):
            return {"statusCode": 400, "body": "❌ Please provide all claim parameters"}
        
        try:
            result = process_claim(claim_id, customer_id, booking_id, claim_type)
            return {"statusCode": 200, "body": f"📋 Claim Status: {result}"}
        except Exception as e:
            return {"statusCode": 400, "body": f"❌ {e}"}

    return {"statusCode": 400, "body": f"❌ Unknown tool: {resource}"}
