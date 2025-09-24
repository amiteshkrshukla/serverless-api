import json
from datetime import datetime
import os

def lambda_handler(event, context):
    """
    This is the main function that Lambda will run.
    'event' contains data from the trigger (API Gateway).
    'context' contains runtime information.
    """
    
    try:
        # Try to use pytz if available
        from pytz import timezone
        indian_timezone = timezone('Asia/Kolkata')
        current_time_in_india = datetime.now(indian_timezone)
        formatted_time = current_time_in_india.strftime("%I:%M:%S %p")  # e.g., 02:35:45 PM
        formatted_date = current_time_in_india.strftime("%A, %d %B %Y")  # e.g., Wednesday, 06 August 2025
        timestamp = current_time_in_india.isoformat()
        timezone_name = "Asia/Kolkata"
        
    except ImportError:
        # Fallback: use UTC+5:30 for India (no daylight saving)
        # India is UTC+5:30
        utc_now = datetime.utcnow()
        india_offset = 5.5  # hours
        india_seconds = int(india_offset * 3600)
        
        # Create a simple timezone-aware datetime
        from datetime import timedelta
        current_time_in_india = utc_now.replace(tzinfo=None) + timedelta(seconds=india_seconds)
        formatted_time = current_time_in_india.strftime("%I:%M:%S %p")
        formatted_date = current_time_in_india.strftime("%A, %d %B %Y")
        timestamp = current_time_in_india.isoformat() + "+05:30"
        timezone_name = "UTC+5:30 (India)"

    # Prepare the success message to send back
    response_body = {
        "message": "Successfully retrieved the time!",
        "date": formatted_date,
        "time_in_india": formatted_time,
        "timestamp": timestamp,
        "timezone": timezone_name,
        "note": "Using pytz library" if 'pytz' in locals() else "Using fallback timezone calculation"
    }
    
    # This is the standard format for an API Gateway response
    # It must include a statusCode and a body (as a JSON string)
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',  # Allow CORS for web browsers
            'Access-Control-Allow-Headers': 'Content-Type',
            'Access-Control-Allow-Methods': 'GET, OPTIONS'
        },
        'body': json.dumps(response_body, indent=2)
    }
