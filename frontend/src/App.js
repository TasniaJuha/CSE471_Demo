import React, { useState, useEffect } from 'react';
import axios from 'axios';
import './index.css';

const API_URL = process.env.REACT_APP_API_URL || '/api/menu';

function App() {
  const [menuItems, setMenuItems] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState('');
  const [editingItem, setEditingItem] = useState(null);
  
  const [formData, setFormData] = useState({
    name: '',
    description: '',
    price: '',
    category: 'Appetizer',
    available: true
  });

  const categories = ['Appetizer', 'Main Course', 'Dessert', 'Beverage', 'Salad', 'Soup'];

  useEffect(() => {
    fetchMenuItems();
  }, []);

  const fetchMenuItems = async () => {
    try {
      setLoading(true);
      const response = await axios.get(API_URL);
      setMenuItems(response.data);
      setError('');
    } catch (err) {
      setError('Failed to fetch menu items. ' + (err.response?.data?.error || err.message));
    } finally {
      setLoading(false);
    }
  };

  const handleInputChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      setError('');
      setSuccess('');

      const itemData = {
        ...formData,
        price: parseFloat(formData.price)
      };

      if (editingItem) {
        await axios.put(`${API_URL}?id=${editingItem._id}`, itemData);
        setSuccess('Menu item updated successfully!');
      } else {
        await axios.post(API_URL, itemData);
        setSuccess('Menu item added successfully!');
      }

      resetForm();
      fetchMenuItems();
    } catch (err) {
      setError('Failed to save menu item. ' + (err.response?.data?.error || err.message));
    }
  };

  const handleEdit = (item) => {
    setEditingItem(item);
    setFormData({
      name: item.name,
      description: item.description || '',
      price: item.price.toString(),
      category: item.category,
      available: item.available
    });
    window.scrollTo({ top: 0, behavior: 'smooth' });
  };

  const handleDelete = async (id) => {
    if (!window.confirm('Are you sure you want to delete this menu item?')) {
      return;
    }

    try {
      setError('');
      await axios.delete(`${API_URL}?id=${id}`);
      setSuccess('Menu item deleted successfully!');
      fetchMenuItems();
    } catch (err) {
      setError('Failed to delete menu item. ' + (err.response?.data?.error || err.message));
    }
  };

  const resetForm = () => {
    setFormData({
      name: '',
      description: '',
      price: '',
      category: 'Appetizer',
      available: true
    });
    setEditingItem(null);
  };

  return (
    <div className="container">
      <div className="header">
        <h1>🍽️ Restaurant Menu Manager</h1>
        <p>Manage your restaurant menu items easily</p>
        <span className="badge">Powered by Flask & React</span>
      </div>

      <div className="menu-container">
        {error && <div className="error">{error}</div>}
        {success && <div className="success">{success}</div>}

        <div className="form-section">
          <h2>{editingItem ? 'Edit Menu Item' : 'Add New Menu Item'}</h2>
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="name">Item Name *</label>
              <input
                type="text"
                id="name"
                name="name"
                value={formData.name}
                onChange={handleInputChange}
                required
                placeholder="e.g., Margherita Pizza"
              />
            </div>

            <div className="form-group">
              <label htmlFor="description">Description</label>
              <textarea
                id="description"
                name="description"
                value={formData.description}
                onChange={handleInputChange}
                placeholder="Brief description of the item"
              />
            </div>

            <div className="form-group">
              <label htmlFor="category">Category *</label>
              <select
                id="category"
                name="category"
                value={formData.category}
                onChange={handleInputChange}
                required
              >
                {categories.map(cat => (
                  <option key={cat} value={cat}>{cat}</option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label htmlFor="price">Price ($) *</label>
              <input
                type="number"
                id="price"
                name="price"
                value={formData.price}
                onChange={handleInputChange}
                required
                min="0"
                step="0.01"
                placeholder="0.00"
              />
            </div>

            <div className="form-group">
              <div className="checkbox-group">
                <input
                  type="checkbox"
                  id="available"
                  name="available"
                  checked={formData.available}
                  onChange={handleInputChange}
                />
                <label htmlFor="available">Available</label>
              </div>
            </div>

            <div style={{ display: 'flex', gap: '10px' }}>
              <button type="submit" className="btn btn-primary">
                {editingItem ? 'Update Item' : 'Add Item'}
              </button>
              {editingItem && (
                <button type="button" className="btn btn-secondary" onClick={resetForm}>
                  Cancel
                </button>
              )}
            </div>
          </form>
        </div>

        <div>
          <h2 style={{ marginBottom: '20px', color: '#333' }}>Menu Items ({menuItems.length})</h2>
          
          {loading ? (
            <div className="loading">Loading menu items...</div>
          ) : menuItems.length === 0 ? (
            <div className="empty-state">
              <h3>No menu items yet</h3>
              <p>Add your first menu item using the form above!</p>
            </div>
          ) : (
            <div className="menu-items">
              {menuItems.map(item => (
                <div key={item._id} className={`menu-item ${!item.available ? 'unavailable' : ''}`}>
                  <h3>{item.name}</h3>
                  <span className="category">{item.category}</span>
                  {item.description && (
                    <p className="description">{item.description}</p>
                  )}
                  <div className="price">${parseFloat(item.price).toFixed(2)}</div>
                  <div className={`status ${item.available ? 'available' : 'unavailable'}`}>
                    {item.available ? 'Available' : 'Unavailable'}
                  </div>
                  <div className="actions">
                    <button
                      className="btn btn-edit"
                      onClick={() => handleEdit(item)}
                    >
                      Edit
                    </button>
                    <button
                      className="btn btn-danger"
                      onClick={() => handleDelete(item._id)}
                    >
                      Delete
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;

