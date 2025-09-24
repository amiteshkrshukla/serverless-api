# 🚀 AWS Lambda Time Service - Automated Doorbell Project

Welcome to your automated, magical doorbell project! This project demonstrates how AWS Lambda and API Gateway work together to create a serverless web service that provides the current time in India.

## 🏗️ Architecture Overview

Think of this project as building an automated, magical doorbell:

- **AWS Lambda** = The "Action" or The Brains
- **Amazon API Gateway** = The "Doorbell" or The Public URL

### How They Work Together

1. **User Request**: User accesses the API Gateway URL in their browser
2. **API Gateway Trigger**: Catches the request and knows which Lambda function to trigger
3. **Lambda Execution**: Wakes up, runs the Python code, calculates Indian time
4. **Response**: Sends the result back through API Gateway to the user's browser

## 📁 Project Structure

```
mini project/
├── lambda_function.py          # Main Lambda function code
├── requirements.txt            # Python dependencies
├── deploy.py                   # Deployment helper script
├── test_local.py              # Local testing script
├── cloudformation-template.yaml # Infrastructure as Code template
└── README.md                   # This file
```

## 🚀 Quick Start Guide

### Option 1: Manual Setup (Recommended for Learning)

#### Step 1: Test Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Test the function locally
python test_local.py
```

#### Step 2: Create Deployment Package
```bash
# Run the deployment script
python deploy.py
```

This creates `lambda_deployment_package.zip` which you'll upload to AWS.

#### Step 3: AWS Lambda Setup
1. Go to [AWS Lambda Console](https://console.aws.amazon.com/lambda/)
2. Click "Create function"
3. Select "Author from scratch"
4. Function name: `getTimeInIndia`
5. Runtime: Python 3.9 (or newer)
6. Click "Create function"
7. Upload the `lambda_deployment_package.zip` file
8. Click "Deploy"

#### Step 4: API Gateway Setup
1. Go to [Amazon API Gateway Console](https://console.aws.amazon.com/apigateway/)
2. Click "Create API"
3. Select "HTTP API" and click "Build"
4. API name: `TimeAPI`
5. Click "Next" through the configuration
6. Click "Create"
7. Go to "Routes" section
8. Click "Create"
9. Method: `GET`, Path: `/getTime`
10. Click "Create"
11. Click on the GET route and "Attach integration"
12. Select "Lambda function" and choose `getTimeInIndia`
13. Click "Attach"

#### Step 5: Test Your API!
1. Copy the Invoke URL from API Gateway dashboard
2. Append `/getTime` to the URL
3. Paste in your browser and press Enter
4. You should see the current time in India!

### Option 2: CloudFormation Deployment (Advanced)

If you're familiar with CloudFormation:

```bash
# Deploy the entire stack
aws cloudformation create-stack \
  --stack-name time-service-stack \
  --template-body file://cloudformation-template.yaml \
  --capabilities CAPABILITY_NAMED_IAM

# Wait for completion, then get outputs
aws cloudformation describe-stacks --stack-name time-service-stack
```

## 🧪 Testing

### Local Testing
```bash
python test_local.py
```

This simulates the Lambda function locally and shows you exactly what the response will look like.

### API Testing
Once deployed, test your API with:

```bash
# Using curl
curl https://your-api-id.execute-api.region.amazonaws.com/getTime

# Using Python requests
import requests
response = requests.get('https://your-api-id.execute-api.region.amazonaws.com/getTime')
print(response.json())
```

## 📊 Expected Response

Your API will return a JSON response like this:

```json
{
  "message": "Successfully retrieved the time!",
  "date": "Wednesday, 06 December 2023",
  "time_in_india": "02:35:45 PM",
  "timestamp": "2023-12-06T14:35:45.123456+05:30",
  "timezone": "Asia/Kolkata"
}
```

## 🔧 Configuration Options

### Lambda Function Settings
- **Timeout**: 30 seconds (plenty for time calculation)
- **Memory**: 128 MB (sufficient for this simple function)
- **Runtime**: Python 3.9+ (supports pytz library)

### API Gateway Settings
- **Protocol**: HTTP API (simpler and cheaper than REST API)
- **CORS**: Enabled for web browser access
- **Stage**: $default (auto-deploys changes)

## 🚨 Troubleshooting

### Common Issues

1. **Import Error: pytz module not found**
   - Make sure you're using the deployment package, not just the Python file
   - Run `python deploy.py` to create the proper package

2. **CORS Errors in Browser**
   - Check that CORS headers are properly set in the Lambda response
   - Verify API Gateway CORS configuration

3. **Function Timeout**
   - Check CloudWatch logs for any errors
   - Verify the pytz library is working correctly

4. **API Gateway 500 Error**
   - Check Lambda function logs in CloudWatch
   - Verify the response format matches API Gateway expectations

### Debugging Steps

1. **Check CloudWatch Logs**
   - Go to Lambda function → Monitor → Logs
   - Look for any error messages

2. **Test Function Directly**
   - Use Lambda console's "Test" button
   - Create a test event and run it

3. **Verify Dependencies**
   - Ensure pytz is included in your deployment package
   - Check that all required Python modules are available

## 🔒 Security Considerations

- **IAM Roles**: Lambda uses minimal required permissions
- **CORS**: Currently allows all origins (`*`) - restrict for production
- **API Keys**: Consider adding API key authentication for production use
- **HTTPS**: API Gateway automatically provides HTTPS endpoints

## 💰 Cost Estimation

This project is very cost-effective:
- **Lambda**: Free tier includes 1M requests/month
- **API Gateway**: Free tier includes 1M API calls/month
- **Data Transfer**: Minimal for simple JSON responses

## 🚀 Next Steps

Once you have this working, consider:

1. **Add More Endpoints**: Time in other timezones, date calculations
2. **Authentication**: Add API keys or JWT tokens
3. **Rate Limiting**: Prevent abuse of your API
4. **Monitoring**: Add CloudWatch alarms and metrics
5. **Custom Domain**: Use your own domain instead of the AWS URL
6. **Frontend**: Build a simple HTML page to call your API

## 📚 Learning Resources

- [AWS Lambda Developer Guide](https://docs.aws.amazon.com/lambda/)
- [Amazon API Gateway Developer Guide](https://docs.aws.amazon.com/apigateway/)
- [Python pytz Documentation](https://pythonhosted.org/pytz/)
- [Serverless Architecture Patterns](https://aws.amazon.com/serverless/)

## 🤝 Contributing

Feel free to improve this project! Some ideas:
- Add more timezone support
- Implement caching
- Add unit tests
- Create a web interface
- Add more date/time utilities

## 📄 License

This project is open source and available under the MIT License.

---

**Happy coding! 🎉**

Your automated doorbell is now ready to ring whenever someone wants to know the time in India!
