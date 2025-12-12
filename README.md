# 🍽️ Mini Restaurant Menu Manager - Flask Edition

A minimal Flask + React application for managing restaurant menu items. **No database required!** Uses in-memory storage for simplicity.

## 🚀 Quick Start (30 seconds!)

### 1. Install Dependencies

```bash
cd restaurant-menu-manager-flask

# Install Python dependencies (only Flask needed!)
pip install Flask flask-cors
```

### 2. Run the Application

```bash
python app.py
```

### 3. Open Browser

Go to: **http://localhost:5000**

That's it! 🎉

**No Node.js needed!** The frontend is pure HTML/CSS/JavaScript served directly by Flask.

## ✨ Features

- ✅ Add, Edit, Delete menu items
- ✅ Categorize items (Appetizer, Main Course, Dessert, etc.)
- ✅ Mark items as available/unavailable
- ✅ Beautiful, responsive UI
- ✅ **No database setup required** - uses in-memory storage
- ✅ Minimal dependencies - just Flask and React

## 📋 Prerequisites

- Python 3.7+ (that's it!)

## 🛠️ How It Works

- **Backend**: Flask API with in-memory storage (Python list)
- **Frontend**: Pure HTML/CSS/JavaScript (no build process!)
- **Storage**: Data stored in memory (resets when server restarts)
- **No Database**: Perfect for demos and quick prototypes!
- **No Node.js**: Everything runs with just Python!

## 📁 Project Structure

```
restaurant-menu-manager-flask/
├── api/
│   └── menu/
│       └── index.py       # Vercel serverless function
├── backend/
│   └── models.py         # In-memory storage model
├── frontend/             # Static frontend (HTML/CSS/JS)
│   └── index.html       # All frontend code in one file!
├── app.py                # Local Flask server
├── requirements.txt      # Just Flask!
└── README.md
```

## 🔧 API Endpoints

All endpoints at `/api/menu`:

- `GET /api/menu` - Get all menu items
- `GET /api/menu?id=<id>` - Get single item
- `POST /api/menu` - Create new item
- `PUT /api/menu?id=<id>` - Update item
- `DELETE /api/menu?id=<id>` - Delete item

## 🌐 Deploy to Vercel (Optional)

1. Push code to GitHub
2. Import to Vercel
3. Set build command: `cd frontend && npm install && npm run build`
4. Set output directory: `frontend/build`
5. Deploy!

**Note**: Data will reset on each serverless function invocation. For persistent storage, add a database.

## 📝 Notes

- Data is stored in memory and resets when the server restarts
- Perfect for demos, prototypes, and learning
- For production with persistent data, add MongoDB or another database
- Only 2 Python dependencies: Flask and flask-cors

## 🎨 Technologies

- **Backend**: Flask (Python)
- **Frontend**: Vanilla JavaScript (HTML/CSS/JS)
- **Storage**: In-memory (Python list)
- **Dependencies**: Just Flask and flask-cors!

## 📄 License

MIT
