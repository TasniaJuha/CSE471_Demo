"""
Simple in-memory storage for menu items
No database required - data persists during server runtime
"""
from datetime import datetime
import uuid

# In-memory storage
_menu_items = []

class MenuItem:
    """Menu Item model with in-memory storage"""
    
    @staticmethod
    def find_all():
        """Get all menu items"""
        return _menu_items.copy()
    
    @staticmethod
    def find_by_id(item_id):
        """Find menu item by ID"""
        for item in _menu_items:
            if item['_id'] == item_id:
                return item.copy()
        return None
    
    @staticmethod
    def create(data):
        """Create a new menu item"""
        item = {
            '_id': str(uuid.uuid4()),
            'name': data.get('name', ''),
            'description': data.get('description', ''),
            'price': float(data.get('price', 0)),
            'category': data.get('category', ''),
            'available': data.get('available', True),
            'created_at': datetime.utcnow().isoformat(),
            'updated_at': datetime.utcnow().isoformat()
        }
        _menu_items.append(item)
        return item.copy()
    
    @staticmethod
    def update(item_id, data):
        """Update a menu item"""
        for i, item in enumerate(_menu_items):
            if item['_id'] == item_id:
                # Update fields
                if 'name' in data:
                    _menu_items[i]['name'] = data['name']
                if 'description' in data:
                    _menu_items[i]['description'] = data['description']
                if 'price' in data:
                    _menu_items[i]['price'] = float(data['price'])
                if 'category' in data:
                    _menu_items[i]['category'] = data['category']
                if 'available' in data:
                    _menu_items[i]['available'] = data['available']
                _menu_items[i]['updated_at'] = datetime.utcnow().isoformat()
                return _menu_items[i].copy()
        return None
    
    @staticmethod
    def delete(item_id):
        """Delete a menu item"""
        for i, item in enumerate(_menu_items):
            if item['_id'] == item_id:
                deleted_item = _menu_items.pop(i)
                return deleted_item.copy()
        return None
