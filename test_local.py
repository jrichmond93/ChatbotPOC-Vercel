"""
Local test script for Vercel serverless functions
Tests the API endpoints locally before deployment
"""
import json
import sys
from datetime import datetime

# Mock request class for local testing
class MockRequest:
    def __init__(self, method='GET', data=None, query=None):
        self.method = method
        self.data = data or {}
        self.query = query or {}
        self.body = json.dumps(data) if data else '{}'
    
    def get_json(self):
        return self.data

def test_chat_api():
    print("\n=== Testing Chat API ===")
    
    # Import the chat handler
    sys.path.append('api')
    from chat import handler as chat_handler
    
    # Test POST request
    test_request = MockRequest(
        method='POST',
        data={
            'message': 'Hello, how are you?',
            'sessionId': 'test-session-123'
        }
    )
    
    result = chat_handler(test_request)
    print(f"Status Code: {result['statusCode']}")
    print(f"Headers: {result['headers']}")
    
    if result['statusCode'] == 200:
        response_data = json.loads(result['body'])
        print(f"Response: {response_data.get('response', 'No response')}")
        print("✅ Chat API test passed")
    else:
        print(f"❌ Chat API test failed: {result['body']}")

def test_suggestions_api():
    print("\n=== Testing Suggestions API ===")
    
    from suggestions import handler as suggestions_handler
    
    # Test GET request
    test_request = MockRequest(method='GET')
    
    result = suggestions_handler(test_request)
    print(f"Status Code: {result['statusCode']}")
    print(f"Headers: {result['headers']}")
    
    if result['statusCode'] == 200:
        response_data = json.loads(result['body'])
        print(f"Suggestions: {response_data.get('suggestions', [])}")
        print("✅ Suggestions API test passed")
    else:
        print(f"❌ Suggestions API test failed: {result['body']}")

def test_tasks_api():
    print("\n=== Testing Tasks API ===")
    
    from tasks import handler as tasks_handler
    
    # Test GET request
    test_request = MockRequest(method='GET')
    
    result = tasks_handler(test_request)
    print(f"Status Code: {result['statusCode']}")
    print(f"Headers: {result['headers']}")
    
    if result['statusCode'] == 200:
        tasks_data = json.loads(result['body'])
        print(f"Tasks count: {len(tasks_data)}")
        print("✅ Tasks API test passed")
    else:
        print(f"❌ Tasks API test failed: {result['body']}")

if __name__ == "__main__":
    print("Starting local API tests...")
    
    try:
        test_chat_api()
        test_suggestions_api()
        test_tasks_api()
        print("\n🎉 All tests completed!")
        
    except Exception as e:
        print(f"\n💥 Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()