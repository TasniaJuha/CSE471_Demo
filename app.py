"""
Flask application for Restaurant Menu Manager
Works both locally and on Vercel serverless
No database required - uses in-memory storage!
No Node.js required - vanilla JavaScript frontend!
"""
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from backend.models import MenuItem
import os

# Serve static files from frontend directory
app = Flask(__name__, static_folder='frontend', static_url_path='')
CORS(app)

@app.route('/api/menu', methods=['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'])
def handle_menu():
    """Handle all menu item operations"""
    
    # Handle CORS preflight
    if request.method == 'OPTIONS':
        response = jsonify({})
        response.headers.add('Access-Control-Allow-Origin', '*')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, PUT, DELETE, OPTIONS')
        return response
    
    try:
        method = request.method
        item_id = request.args.get('id')
        
        if method == 'GET':
            if item_id:
                # Get single item
                item = MenuItem.find_by_id(item_id)
                if not item:
                    return jsonify({'error': 'Menu item not found'}), 404
                return jsonify(item), 200
            else:
                # Get all items
                items = MenuItem.find_all()
                return jsonify(items), 200
        
        elif method == 'POST':
            # Create new item
            data = request.get_json()
            
            # Validate required fields
            if not data or 'name' not in data or 'price' not in data or 'category' not in data:
                return jsonify({'error': 'Missing required fields: name, price, category'}), 400
            
            # Validate price
            try:
                data['price'] = float(data['price'])
                if data['price'] < 0:
                    return jsonify({'error': 'Price must be non-negative'}), 400
            except (ValueError, TypeError):
                return jsonify({'error': 'Invalid price format'}), 400
            
            # Set defaults
            data.setdefault('available', True)
            data.setdefault('description', '')
            
            item = MenuItem.create(data)
            return jsonify(item), 201
        
        elif method == 'PUT':
            # Update item
            if not item_id:
                return jsonify({'error': 'Item ID is required'}), 400
            
            data = request.get_json()
            if not data:
                return jsonify({'error': 'No data provided'}), 400
            
            # Convert price if provided
            if 'price' in data:
                try:
                    data['price'] = float(data['price'])
                    if data['price'] < 0:
                        return jsonify({'error': 'Price must be non-negative'}), 400
                except (ValueError, TypeError):
                    return jsonify({'error': 'Invalid price format'}), 400
            
            item = MenuItem.update(item_id, data)
            if not item:
                return jsonify({'error': 'Menu item not found'}), 404
            return jsonify(item), 200
        
        elif method == 'DELETE':
            # Delete item
            if not item_id:
                return jsonify({'error': 'Item ID is required'}), 400
            
            item = MenuItem.delete(item_id)
            if not item:
                return jsonify({'error': 'Menu item not found'}), 404
            return jsonify({'message': 'Item deleted successfully', 'item': item}), 200
        
        else:
            return jsonify({'error': f'Method {method} not allowed'}), 405
    
    except Exception as e:
        print(f'API Error: {str(e)}')
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/')
def index():
    """Serve the frontend HTML file"""
    return send_from_directory('frontend', 'index.html')

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8001))
    print(f'\n🚀 Server starting on http://localhost:{port}')
    print('📝 API available at http://localhost:8001/api/menu')
    print('🌐 Frontend available at http://localhost:8001/')
    print('💡 No database required - using in-memory storage!')
    print('💡 No Node.js required - using vanilla JavaScript!\n')
    
    # Serve static files from frontend directory
    app.static_folder = 'frontend'
    app.run(host='0.0.0.0', port=port, debug=True)

