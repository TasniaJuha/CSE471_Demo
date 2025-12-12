# Quick Deployment Guide to Vercel (Flask Edition)

## Prerequisites Checklist

- [ ] Python 3.9+ installed
- [ ] Node.js installed (v14+)
- [ ] MongoDB Atlas account created
- [ ] Vercel account created
- [ ] Git repository (GitHub/GitLab/Bitbucket)

## Step-by-Step Deployment

### 1. Install Dependencies Locally (Optional but Recommended)

```bash
cd restaurant-menu-manager-flask

# Python dependencies
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# Node.js dependencies
npm run install-all
```

### 2. Set Up MongoDB Atlas

1. **Create Account**: Go to [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas) and sign up (free tier available)

2. **Create Cluster**:
   - Click "Build a Database"
   - Choose FREE (M0) tier
   - Select a cloud provider and region
   - Click "Create"

3. **Create Database User**:
   - Go to "Database Access" → "Add New Database User"
   - Choose "Password" authentication
   - Create username and password (save these!)
   - Set privileges to "Atlas admin" or "Read and write to any database"
   - Click "Add User"

4. **Whitelist IP Addresses**:
   - Go to "Network Access" → "Add IP Address"
   - Click "Allow Access from Anywhere" (for demo purposes)
   - Or add specific IPs for production
   - Click "Confirm"

5. **Get Connection String**:
   - Go to "Clusters" → Click "Connect"
   - Choose "Connect your application"
   - Copy the connection string
   - Replace `<password>` with your database user password
   - Replace `<dbname>` with `restaurant-menu` (or your choice)
   - Example: `mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/restaurant-menu?retryWrites=true&w=majority`

### 3. Deploy to Vercel

#### Option A: Using Vercel CLI (Recommended for First Time)

```bash
# Install Vercel CLI globally
npm install -g vercel

# Login to Vercel
vercel login

# Navigate to project directory
cd restaurant-menu-manager-flask

# Deploy
vercel

# Follow prompts:
# - Set up and deploy? → Yes
# - Which scope? → Select your account
# - Link to existing project? → No
# - Project name? → restaurant-menu-manager-flask (or your choice)
# - Directory? → ./
# - Override settings? → No
```

After first deployment, you'll get a URL like `https://restaurant-menu-manager-flask.vercel.app`

#### Option B: Using Vercel Dashboard

1. **Push to Git**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```

2. **Import to Vercel**:
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your Git repository
   - Click "Import"

3. **Configure Project**:
   - **Framework Preset**: Other
   - **Root Directory**: `./` (leave as is)
   - **Build Command**: `cd frontend && npm install && npm run build`
   - **Output Directory**: `frontend/build`
   - **Install Command**: Leave empty (Vercel will auto-detect)
   - **Python Version**: 3.9 (or latest available)

4. **Add Environment Variables**:
   - Click "Environment Variables"
   - Add the following:
     - **Name**: `MONGODB_URI`
     - **Value**: Your MongoDB connection string
     - **Environment**: Production, Preview, Development (select all)
     - **Name**: `MONGODB_DB` (optional)
     - **Value**: `restaurant-menu`
     - **Environment**: Production, Preview, Development
   - Click "Save"

5. **Deploy**:
   - Click "Deploy"
   - Wait for deployment to complete

### 4. Update API URL After First Deployment

After deployment, you'll get a URL. Update the environment variable:

1. Go to Vercel Dashboard → Your Project → Settings → Environment Variables
2. Add or update:
   - **Name**: `REACT_APP_API_URL`
   - **Value**: `https://your-app.vercel.app/api/menu`
   - **Environment**: Production, Preview, Development
3. Click "Save"
4. Go to Deployments → Click "..." on latest deployment → "Redeploy"

### 5. Verify Deployment

1. Visit your Vercel URL
2. Try adding a menu item
3. Check if it appears in the list
4. Test edit and delete functionality

## Troubleshooting

### Build Fails

- Check Vercel build logs for specific errors
- Ensure all dependencies are in `requirements.txt` and `package.json`
- Verify build command is correct
- Check Python version (should be 3.9+)

### MongoDB Connection Issues

- Verify MONGODB_URI is set correctly in Vercel
- Check MongoDB Atlas IP whitelist
- Ensure database user has correct permissions
- Test connection string locally first
- Make sure `dnspython` is in requirements.txt for MongoDB Atlas

### Python Serverless Function Issues

- Check that `api/menu/index.py` exists
- Verify Python runtime is set to 3.9+ in vercel.json
- Check function logs in Vercel dashboard
- Ensure all imports are correct

### API Not Working

- Check Vercel function logs
- Verify API routes are in `/api/menu` folder
- Ensure CORS headers are set correctly
- Check network tab in browser console

### Frontend Not Loading

- Verify output directory is `frontend/build`
- Check that React build completed successfully
- Ensure vercel.json rewrites are correct

## Environment Variables Summary

Required in Vercel:
- `MONGODB_URI`: Your MongoDB Atlas connection string
- `MONGODB_DB`: Your database name (optional, extracted from URI if not provided)
- `REACT_APP_API_URL`: Your Vercel app URL + `/api/menu` (set after first deployment)

## Next Steps

- Customize the UI
- Add authentication
- Add image uploads
- Implement search/filter
- Add more features as needed

