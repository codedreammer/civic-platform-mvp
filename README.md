# 🗳️ Civic Voting Platform MVP

A modern web platform for civic engagement, allowing citizens to report issues, vote on priorities, and track government responses.

## ✨ Features

- **Issue Reporting**: Citizens can report local issues and problems
- **Voting System**: Like and prioritize community issues
- **Comments**: Discuss issues with other community members
- **Party Information**: View information about political parties
- **Secure Authentication**: Fingerprint-based login system
- **Real-time Updates**: Live updates on issue status

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   python init_db.py
   ```

6. **Start the server**
   ```bash
   uvicorn app:app --reload --host 0.0.0.0 --port 8000
   ```

### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start development server**
   ```bash
   npm start
   ```

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `ENVIRONMENT` | Deployment environment | `development` |
| `DATABASE_URL` | Database connection string | `sqlite:///../Database/civic.db` |
| `SECRET_KEY` | Application secret key | - |
| `DEBUG` | Enable debug mode | `True` |

### Security Features

- ✅ Input validation and sanitization
- ✅ SQL injection prevention
- ✅ CORS protection
- ✅ Rate limiting ready
- ✅ Secure session management
- ✅ Error handling and logging

## 🏗️ Project Structure

```
civic-platform-mvp/
├── backend/
│   ├── routes/          # API endpoints
│   ├── schemas/         # Pydantic models
│   ├── models.py        # Database models
│   ├── database.py      # Database configuration
│   ├── app.py          # FastAPI application
│   └── init_db.py      # Database initialization
├── frontend/
│   ├── src/
│   │   ├── components/  # React components
│   │   └── app.js      # Main application
│   └── package.json
└── Database/
    └── civic.db        # SQLite database
```

## 🔄 Development Workflow

1. **Make changes** to your code
2. **Test locally** using the development servers
3. **Run tests** (when available)
4. **Check API docs** at `/docs` endpoint
5. **Deploy** to your preferred platform

## 🚀 Deployment

### Production Checklist

- [ ] Update `ENVIRONMENT=production` in `.env`
- [ ] Set secure `SECRET_KEY`
- [ ] Configure production database
- [ ] Update CORS origins
- [ ] Set up HTTPS
- [ ] Configure logging
- [ ] Set up monitoring

### Recommended Platforms

- **Backend**: AWS Lambda, Heroku, DigitalOcean
- **Frontend**: Vercel, Netlify, AWS S3 + CloudFront
- **Database**: PostgreSQL, AWS RDS

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🆘 Support

If you encounter any issues:

1. Check the [API documentation](http://localhost:8000/docs)
2. Review the logs in the console
3. Create an issue in the repository

## 🔮 Future Enhancements

- [ ] User profiles and authentication
- [ ] Email notifications
- [ ] Mobile app
- [ ] Advanced analytics
- [ ] Multi-language support
- [ ] Integration with government APIs