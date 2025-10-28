# 🛒 NLP Shopping Cart - Voice-Enabled E-commerce Platform

A complete full-stack e-commerce application that allows users to shop using natural voice commands. Built with Next.js frontend and Python FastAPI backend with advanced NLP processing.

## 🌟 Features

### Frontend (Next.js)
- **Modern E-commerce UI**: Amazon-like product catalog and shopping experience
- **Voice Recognition**: Real-time speech-to-text using Web Speech API
- **Interactive Shopping Cart**: Add, remove, and modify items with voice or clicks
- **Responsive Design**: Works seamlessly on desktop and mobile
- **Product Filtering**: Browse by categories and search functionality
- **Real-time Updates**: Instant cart updates and voice feedback

### Backend (Python FastAPI)
- **Advanced NLP Processing**: Sophisticated intent classification and entity extraction
- **Voice Command Understanding**: Processes complex natural language shopping commands
- **RESTful API**: Complete product catalog and cart management endpoints
- **High Performance**: Fast response times with async processing
- **Extensible Architecture**: Easy to add new products and NLP capabilities

## 🎤 Voice Commands Examples

```
"Add 2 medium blue t-shirts to my cart"
"Put 3 large running shoes size 10 in the basket"
"I want a black leather wallet"
"Remove the last item from cart"
"Clear my entire cart"
"Add premium cotton t-shirt size large"
"Buy wireless headphones for $89"
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm
- Python 3.8+
- Modern browser with Web Speech API support (Chrome/Safari recommended)

### Option 1: Automated Setup (Recommended)
```bash
# Clone the repository
git clone <repository-url>
cd nlp-shopping-cart

# Run the startup script (starts both frontend and backend)
./start-project.sh
```

### Option 2: Manual Setup

#### Backend Setup
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start backend server
python start.py
```

#### Frontend Setup
```bash
cd nlp-shopping-cart

# Install dependencies
npm install

# Start frontend server
npm run dev
```

## 🌐 Access Points

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Alternative API Docs**: http://localhost:8000/redoc

## 🏗️ Project Structure

```
nlp-shopping-cart/
├── 📁 nlp-shopping-cart/          # Next.js Frontend
│   ├── 📁 src/
│   │   ├── 📁 app/                # App router pages
│   │   ├── 📁 components/         # React components
│   │   └── 📁 data/              # Product catalog
│   ├── package.json
│   └── tailwind.config.js
├── 📁 backend/                    # Python FastAPI Backend
│   ├── main.py                   # FastAPI application
│   ├── nlp_processor.py          # Advanced NLP engine
│   ├── start.py                  # Server startup script
│   ├── requirements.txt          # Python dependencies
│   └── Dockerfile               # Container configuration
├── start-project.sh              # Automated startup script
└── PROJECT_README.md            # This file
```

## 🧠 NLP Processing Pipeline

### Intent Classification
- **ADD_ITEM**: "Add 2 shirts", "I want headphones"
- **REMOVE_ITEM**: "Remove last item", "Delete the blue shirt"
- **CLEAR_CART**: "Clear cart", "Empty basket"
- **SEARCH_PRODUCT**: "Find running shoes", "Show me wallets"

### Entity Extraction
- **Quantity**: 1, 2, three, a pair of
- **Product Name**: Fuzzy matching with product catalog
- **Size**: XS, S, M, L, XL, shoe sizes (7-12), waist sizes (28-42)
- **Color**: Red, blue, navy, dark blue, etc.
- **Price**: $25.99, 30 dollars, for $50

### Confidence Scoring
Each extraction includes confidence scores (0.0-1.0) for reliability assessment.

## 🛠️ Technology Stack

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first styling
- **Lucide React**: Beautiful icons
- **Web Speech API**: Browser voice recognition

### Backend
- **FastAPI**: Modern Python web framework
- **Pydantic**: Data validation and serialization
- **Uvicorn**: High-performance ASGI server
- **Regular Expressions**: Pattern matching for NLP
- **CORS**: Cross-origin resource sharing

## 📊 API Endpoints

### Core Shopping API
```
POST /api/process-command     # Process voice commands
GET  /api/products           # Get all products
GET  /api/products/{id}      # Get specific product
GET  /api/search?q={query}   # Search products
```

### Advanced Analysis
```
POST /api/analyze-command    # Detailed NLP analysis
GET  /api/products/category/{category}  # Filter by category
```

## 🎯 Use Cases

### E-commerce Applications
- Voice-enabled shopping for accessibility
- Hands-free shopping while multitasking
- Mobile shopping with voice input
- Smart speaker integration potential

### Business Benefits
- Improved user experience and accessibility
- Reduced friction in shopping process
- Innovative competitive advantage
- Data insights from voice interactions

## 🔧 Customization

### Adding New Products
Edit `backend/main.py` PRODUCTS list or `nlp-shopping-cart/src/data/products.ts`

### Extending Voice Commands
1. Add new intent patterns in `backend/nlp_processor.py`
2. Update entity extraction methods
3. Enhance product name mappings

### UI Customization
- Modify Tailwind classes in components
- Update color scheme in `tailwind.config.js`
- Add new product categories and filters

## 🐳 Docker Deployment

### Backend Only
```bash
cd backend
docker build -t nlp-shopping-backend .
docker run -p 8000:8000 nlp-shopping-backend
```

### Full Stack (Docker Compose)
```yaml
# docker-compose.yml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
  frontend:
    build: ./nlp-shopping-cart
    ports:
      - "3000:3000"
    depends_on:
      - backend
```

## 🧪 Testing

### Backend Testing
```bash
cd backend
# Test voice command processing
curl -X POST "http://localhost:8000/api/process-command" \
     -H "Content-Type: application/json" \
     -d '{"command": "add 2 blue shirts to cart"}'
```

### Frontend Testing
1. Open http://localhost:3000
2. Click the microphone button
3. Speak a command like "Add premium cotton t-shirt"
4. Verify the item appears in cart

## 🔍 Troubleshooting

### Common Issues

**Voice Recognition Not Working**
- Use Chrome or Safari browser
- Allow microphone permissions
- Check for HTTPS in production

**Backend Connection Errors**
- Ensure backend is running on port 8000
- Check CORS configuration
- Verify network connectivity

**Module Import Errors**
- Activate Python virtual environment
- Install requirements: `pip install -r requirements.txt`

### Performance Optimization

**Frontend**
- Enable Next.js production build: `npm run build && npm start`
- Implement product image optimization
- Add caching for API responses

**Backend**
- Use Redis for session storage
- Implement database for product catalog
- Add request rate limiting

## 🚀 Future Enhancements

### Planned Features
- [ ] User authentication and profiles
- [ ] Persistent shopping carts
- [ ] Payment processing integration
- [ ] Advanced product recommendations
- [ ] Multi-language support
- [ ] Voice feedback (text-to-speech)
- [ ] Mobile app version
- [ ] Integration with external NLP services (OpenAI, Google Cloud)

### Advanced NLP Features
- [ ] Context-aware conversations
- [ ] Sentiment analysis
- [ ] Product comparison via voice
- [ ] Natural language product search
- [ ] Voice-based checkout process

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Web Speech API for voice recognition capabilities
- FastAPI team for the excellent Python framework
- Next.js team for the React framework
- Tailwind CSS for utility-first styling
- The open-source community for inspiration and tools

## 📞 Support

For questions, issues, or contributions:
- Open an issue on GitHub
- Check the troubleshooting section
- Review the API documentation at `/docs`

---

**Happy Voice Shopping! 🛒🎤**