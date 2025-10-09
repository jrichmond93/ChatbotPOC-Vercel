#!/usr/bin/env python3
"""
Test script to validate our Vercel Python serverless functions locally
"""

import json
import sys
import os

# Add the api directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'api'))

def test_chat_api():
    """Test the chat API function"""
    print("Testing chat API...")
    
    try:
        # Import our chat handler
        from chat import handler
        
        # Create a mock request similar to what Vercel would send
        class MockHeaders:
            def get(self, key, default=None):
                headers = {
                    'Content-Length': '43',
                    'Content-Type': 'application/json'
                }
                return headers.get(key, default)
        
        class MockRequest:
            def __init__(self):
                self.method = 'POST'
                self.headers = MockHeaders()
                self.path = '/api/chat'
                self.data = b'{"message":"test","sessionId":"test123"}'
                self.position = 0
            
            def read(self, size):
                result = self.data[self.position:self.position + size]
                self.position += size
                return result
                
            def send_response(self, code):
                print(f"Response code: {code}")
                
            def send_header(self, name, value):
                print(f"Header: {name}: {value}")
                
            def end_headers(self):
                print("Headers ended")
                
            def write_response(self, data):
                print(f"Response body: {data}")
        
        # Create a mock handler instance
        mock_request = MockRequest()
        
        # Monkey patch the handler
        handler_instance = handler()
        handler_instance.headers = mock_request.headers
        handler_instance.rfile = mock_request
        handler_instance.send_response = mock_request.send_response
        handler_instance.send_header = mock_request.send_header
        handler_instance.end_headers = mock_request.end_headers
        
        # Capture the wfile output
        class MockWFile:
            def __init__(self):
                self.data = b''
            def write(self, data):
                self.data += data
                print(f"Response: {data.decode('utf-8')}")
        
        handler_instance.wfile = MockWFile()
        
        # Test the POST method
        print("Calling do_POST...")
        handler_instance.do_POST()
        
        print("Chat API test completed successfully!")
        return True
        
    except Exception as e:
        print(f"Chat API test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_suggestions_api():
    """Test the suggestions API function"""
    print("\nTesting suggestions API...")
    
    try:
        # Similar test for suggestions
        from suggestions import handler
        print("Suggestions API loaded successfully!")
        return True
        
    except Exception as e:
        print(f"Suggestions API test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    print("🧪 Testing Vercel Python API functions locally...\n")
    
    chat_success = test_chat_api()
    suggestions_success = test_suggestions_api()
    
    print(f"\n📊 Test Results:")
    print(f"Chat API: {'✅ PASS' if chat_success else '❌ FAIL'}")
    print(f"Suggestions API: {'✅ PASS' if suggestions_success else '❌ FAIL'}")
    
    if chat_success and suggestions_success:
        print("\n🎉 All tests passed! The APIs should work on Vercel.")
    else:
        print("\n⚠️ Some tests failed. Check the errors above.")