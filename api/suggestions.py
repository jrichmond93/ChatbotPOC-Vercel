from http.server import BaseHTTPRequestHandler
import json
import random

class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_POST(self):
        try:
            # Get request body
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length > 0:
                post_data = self.rfile.read(content_length)
                body = json.loads(post_data.decode('utf-8'))
            else:
                body = {}
                
            is_follow_up = body.get('isFollowUp', False)
            request_context = body.get('context', {})
            
            # Suggestion pools
            initial_suggestions = [
                "Tell me about the stock market",
                "What's your favorite stock?",
                "How do I start investing?",
                "Explain market volatility",
                "What are blue chip stocks?"
            ]
            
            follow_up_suggestions = [
                "Tell me more about that",
                "What else should I know?",
                "Any investment tips?",
                "How does that affect prices?",
                "What about risk management?"
            ]
            
            stock_context = request_context.get('stock', {})
            stock_symbol = stock_context.get('symbol', 'this stock') if isinstance(stock_context, dict) else 'this stock'
            
            stock_suggestions = [
                f"What's driving {stock_symbol}'s performance?",
                f"Should I invest in {stock_symbol}?",
                f"What are {stock_symbol}'s competitors?",
                "What's the company's outlook?",
                "How volatile is this stock?"
            ]
            
            # Choose appropriate suggestion pool
            if request_context.get('page') == 'stocks' and stock_context:
                suggestions_pool = stock_suggestions
            elif is_follow_up:
                suggestions_pool = follow_up_suggestions
            else:
                suggestions_pool = initial_suggestions
            
            # Return 3 random suggestions
            selected_suggestions = random.sample(suggestions_pool, min(3, len(suggestions_pool)))
            
            response = {'suggestions': selected_suggestions}
            
            # Send response
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            
            # Send response body
            self.wfile.write(json.dumps(response).encode('utf-8'))
            
        except Exception as e:
            # Error response
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))