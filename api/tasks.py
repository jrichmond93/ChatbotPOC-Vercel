import json

def handler(request):
    """
    Simple tasks API endpoint for Vercel serverless functions
    Returns mock task data for demo purposes
    """
    
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Headers': 'Content-Type',
                'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS'
            },
            'body': ''
        }
    
    method = request.method
    
    # Mock task data
    mock_tasks = [
        {"id": 1, "title": "Learn React and Python integration", "completed": False},
        {"id": 2, "title": "Deploy to Vercel successfully", "completed": True},
        {"id": 3, "title": "Test ChatBot functionality", "completed": False}
    ]
    
    headers = {
        'Access-Control-Allow-Origin': '*',
        'Access-Control-Allow-Headers': 'Content-Type',
        'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
        'Content-Type': 'application/json'
    }
    
    try:
        if method == 'GET':
            # Return all tasks
            return {
                'statusCode': 200,
                'headers': headers,
                'body': json.dumps(mock_tasks)
            }
        
        elif method == 'POST':
            # Create new task
            if hasattr(request, 'get_json'):
                body = request.get_json() or {}
            else:
                body_str = getattr(request, 'data', b'').decode('utf-8')
                if not body_str and hasattr(request, 'body'):
                    body_str = request.body
                body = json.loads(body_str) if body_str else {}
            new_task = {
                'id': len(mock_tasks) + 1,
                'title': body.get('title', 'New Task'),
                'completed': False
            }
            mock_tasks.append(new_task)
            
            return {
                'statusCode': 201,
                'headers': headers,
                'body': json.dumps(new_task)
            }
        
        else:
            return {
                'statusCode': 405,
                'headers': headers,
                'body': json.dumps({'error': 'Method not allowed'})
            }
            
    except Exception as e:
        return {
            'statusCode': 500,
            'headers': headers,
            'body': json.dumps({'error': str(e)})
        }