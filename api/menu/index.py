"""
Vercel serverless function for menu API
Handles all CRUD operations for menu items
Uses in-memory storage - no database required!
"""
import sys
import os
import json

# Add parent directory to path for imports
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(os.path.dirname(current_dir))
sys.path.insert(0, parent_dir)

from backend.models import MenuItem

def handler(req, res):
    """
    Vercel serverless function handler
    req: Request object with method, query, body
    res: Response object with status(), json(), end()
    """
    
    # Set CORS headers
    res.setHeader('Access-Control-Allow-Origin', '*')
    res.setHeader('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Authorization')
    
    # Handle CORS preflight
    if req.method == 'OPTIONS':
        res.status(200).end()
        return
    
    try:
        method = req.method
        item_id = req.query.get('id') if hasattr(req, 'query') and req.query else None
        
        # Parse request body
        body = {}
        if method in ['POST', 'PUT']:
            if hasattr(req, 'body') and req.body:
                try:
                    body = json.loads(req.body) if isinstance(req.body, str) else req.body
                except json.JSONDecodeError:
                    body = {}
        
        if method == 'GET':
            if item_id:
                # Get single item
                item = MenuItem.find_by_id(item_id)
                if not item:
                    res.status(404).json({'error': 'Menu item not found'})
                    return
                res.status(200).json(item)
            else:
                # Get all items
                items = MenuItem.find_all()
                res.status(200).json(items)
        
        elif method == 'POST':
            # Validate required fields
            if not body or 'name' not in body or 'price' not in body or 'category' not in body:
                res.status(400).json({'error': 'Missing required fields: name, price, category'})
                return
            
            # Validate and convert price
            try:
                price = float(body['price'])
                if price < 0:
                    res.status(400).json({'error': 'Price must be non-negative'})
                    return
                body['price'] = price
            except (ValueError, TypeError):
                res.status(400).json({'error': 'Invalid price format'})
                return
            
            # Set defaults
            body.setdefault('available', True)
            body.setdefault('description', '')
            
            item = MenuItem.create(body)
            res.status(201).json(item)
        
        elif method == 'PUT':
            if not item_id:
                res.status(400).json({'error': 'Item ID is required'})
                return
            
            if not body:
                res.status(400).json({'error': 'No data provided'})
                return
            
            # Validate price if provided
            if 'price' in body:
                try:
                    price = float(body['price'])
                    if price < 0:
                        res.status(400).json({'error': 'Price must be non-negative'})
                        return
                    body['price'] = price
                except (ValueError, TypeError):
                    res.status(400).json({'error': 'Invalid price format'})
                    return
            
            item = MenuItem.update(item_id, body)
            if not item:
                res.status(404).json({'error': 'Menu item not found'})
                return
            res.status(200).json(item)
        
        elif method == 'DELETE':
            if not item_id:
                res.status(400).json({'error': 'Item ID is required'})
                return
            
            item = MenuItem.delete(item_id)
            if not item:
                res.status(404).json({'error': 'Menu item not found'})
                return
            res.status(200).json({'message': 'Item deleted successfully', 'item': item})
        
        else:
            res.status(405).json({'error': f'Method {method} not allowed'})
    
    except Exception as e:
        print(f'API Error: {str(e)}')
        import traceback
        traceback.print_exc()
        res.status(500).json({'error': str(e) or 'Internal server error'})
