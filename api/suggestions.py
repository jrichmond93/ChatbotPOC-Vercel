import json
import random
from datetime import datetime

def handler(request):
    """Vercel serverless function handler for suggestions"""
    
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type'
            },
            'body': ''
        }
    
    # Handle both GET and POST requests
    if request.method not in ['GET', 'POST']:
        return {
            'statusCode': 405,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': 'Method not allowed'})
        }
    
    try:
        # Parse request data
        if request.method == 'POST':
            if hasattr(request, 'get_json'):
                body = request.get_json() or {}
            else:
                body_str = getattr(request, 'data', b'').decode('utf-8')
                if not body_str and hasattr(request, 'body'):
                    body_str = request.body
                body = json.loads(body_str) if body_str else {}
                
            is_follow_up = body.get('isFollowUp', False)
            request_context = body.get('context', {})
        else:
            # GET request - use query parameters
            query_params = getattr(request, 'args', {})
            if hasattr(request, 'query'):
                query_params = request.query
            
            context_param = query_params.get('context', 'general')
            is_follow_up = context_param == 'followup'
            request_context = {'page': context_param}
            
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
        
        response_data = {
            'suggestions': selected_suggestions,
            'context': request_context.get('page', 'general'),
            'timestamp': datetime.now().isoformat()
        }
        
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps(response_data)
        }
        
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json'
            },
            'body': json.dumps({'error': str(e)})
        }