#!/usr/bin/env python3
"""
Local test script for the Lambda function
This allows you to test your function locally before deploying to AWS
"""

import json
import argparse
from datetime import datetime
from pytz import timezone

def lambda_handler(event, context):
    """
    This is the main function that Lambda will run.
    'event' contains data from the trigger (API Gateway).
    'context' contains runtime information.
    """
    
    # Define the Indian timezone
    indian_timezone = timezone('Asia/Kolkata')
    
    # Get the current time and format it
    current_time_in_india = datetime.now(indian_timezone)
    formatted_time = current_time_in_india.strftime("%I:%M:%S %p")  # e.g., 02:35:45 PM
    formatted_date = current_time_in_india.strftime("%A, %d %B %Y")  # e.g., Wednesday, 06 August 2025

    # Prepare the success message to send back
    response_body = {
        "message": "Successfully retrieved the time!",
        "date": formatted_date,
        "time_in_india": formatted_time,
        "timestamp": current_time_in_india.isoformat(),
        "timezone": "Asia/Kolkata"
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

def test_function():
    """Test the Lambda function locally"""
    print("🧪 Testing Lambda Function Locally")
    print("=" * 40)
    
    # Mock event and context (similar to what API Gateway would send)
    mock_event = {
        "httpMethod": "GET",
        "path": "/getTime",
        "headers": {},
        "queryStringParameters": None
    }
    
    mock_context = type('MockContext', (), {
        'function_name': 'getTimeInIndia',
        'function_version': '$LATEST',
        'invoked_function_arn': 'arn:aws:lambda:us-east-1:123456789012:function:getTimeInIndia'
    })()
    
    try:
        # Call the function
        result = lambda_handler(mock_event, mock_context)
        
        print("✅ Function executed successfully!")
        print(f"Status Code: {result['statusCode']}")
        print(f"Headers: {result['headers']}")
        print("\nResponse Body:")
        
        # Parse and pretty print the JSON response
        response_body = json.loads(result['body'])
        print(json.dumps(response_body, indent=2))
        
        # Validate the response structure
        required_fields = ['message', 'date', 'time_in_india', 'timestamp', 'timezone']
        missing_fields = [field for field in required_fields if field not in response_body]
        
        if missing_fields:
            print(f"\n⚠️  Missing fields: {missing_fields}")
        else:
            print("\n✅ All required fields present!")
            
    except Exception as e:
        print(f"❌ Error testing function: {e}")
        import traceback
        traceback.print_exc()

def main():
    parser = argparse.ArgumentParser(description="Local tester for Lambda time function")
    parser.add_argument("--json-only", action="store_true", help="Print only the JSON body")
    args = parser.parse_args()

    # Mock event and context (similar to what API Gateway would send)
    mock_event = {
        "httpMethod": "GET",
        "path": "/getTime",
        "headers": {},
        "queryStringParameters": None
    }

    mock_context = type('MockContext', (), {
        'function_name': 'getTimeInIndia',
        'function_version': '$LATEST',
        'invoked_function_arn': 'arn:aws:lambda:us-east-1:123456789012:function:getTimeInIndia'
    })()

    if args.json_only:
        result = lambda_handler(mock_event, mock_context)
        # Print only the JSON body
        print(result["body"])
    else:
        test_function()

if __name__ == "__main__":
    main()
