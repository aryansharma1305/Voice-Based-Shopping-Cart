# 🛒 NLP Shopping Cart - AI-Powered Voice Shopping Platform

<div align="center">

![Next.js](https://img.shields.io/badge/Next.js-16.0-black?style=for-the-badge&logo=next.js)
![React](https://img.shields.io/badge/React-19.2-61DAFB?style=for-the-badge&logo=react)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python)
![TypeScript](https://img.shields.io/badge/TypeScript-5.0-3178C6?style=for-the-badge&logo=typescript)
![Tailwind CSS](https://img.shields.io/badge/Tailwind-4.0-38B2AC?style=for-the-badge&logo=tailwind-css)

**Shop with your voice! A modern e-commerce platform powered by advanced Natural Language Processing.**

[Features](#-features) • [Quick Start](#-quick-start) • [API Docs](#-api-documentation) • [Voice Commands](#-voice-commands)

</div>

---

## 📖 Overview

NLP Shopping Cart is a full-stack e-commerce application that revolutionizes online shopping by allowing users to add, remove, and manage items using natural voice commands. Built with cutting-edge technologies including Next.js 16, React 19, FastAPI, and advanced NLP processing.

### ✨ Key Highlights

- 🎤 **Voice-First Shopping**: Natural language processing for intuitive voice commands
- 🚀 **Lightning Fast**: Built with Next.js 16 and FastAPI for optimal performance
- 🎨 **Beautiful UI**: Modern, responsive design with Tailwind CSS 4
- 🧠 **Smart AI**: Advanced intent classification and entity extraction
- ♿ **Accessible**: Voice control makes shopping accessible to everyone
- 📱 **Responsive**: Works seamlessly on desktop and mobile devices

---

## 🌟 Features

### Frontend (Next.js + React)

- ✅ **Real-time Voice Recognition** using Web Speech API
- ✅ **Interactive Product Catalog** with filtering and search
- ✅ **Dynamic Shopping Cart** with instant updates
- ✅ **Category Filtering** for easy product discovery
- ✅ **Responsive Design** with beautiful glassmorphism effects
- ✅ **Animated UI** with smooth transitions and feedback
- ✅ **Toast Notifications** for user actions
- ✅ **Voice Assistant Sidebar** with real-time status

### Backend (Python + FastAPI)

- ✅ **Advanced NLP Processing** for command understanding
- ✅ **Intent Classification** (add, remove, clear, search)
- ✅ **Entity Extraction** (quantity, size, color, price)
- ✅ **Fuzzy Product Matching** for flexible searches
- ✅ **RESTful API** with full CRUD operations
- ✅ **Auto-generated API Documentation** (Swagger/ReDoc)
- ✅ **CORS Support** for cross-origin requests
- ✅ **High Performance** with async/await patterns

---

## 🚀 Quick Start

### Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** 18.0 or higher ([Download](https://nodejs.org/))
- **Python** 3.8 or higher ([Download](https://www.python.org/))
- **npm** or **yarn** package manager
- **Modern Browser** (Chrome or Safari recommended for voice features)

### Installation

#### Option 1: Automated Setup (Recommended) ⚡

```bash
# Clone the repository
git clone <your-repository-url>
cd "Deep Learning Project"

# Make the startup script executable (if needed)
chmod +x start-project.sh

# Run the automated startup script
./start-project.sh
```

The script will:
1. ✅ Set up Python virtual environment
2. ✅ Install all backend dependencies
3. ✅ Install all frontend dependencies
4. ✅ Start both servers concurrently

#### Option 2: Manual Setup 🔧

**Step 1: Backend Setup**

```bash
cd backend

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start the backend server
python start.py
```

**Step 2: Frontend Setup**

```bash
cd nlp-shopping-cart

# Install dependencies
npm install

# Start development server
npm run dev
```

---

## 🌐 Access the Application

Once both servers are running:

| Service | URL | Description |
|---------|-----|-------------|
| **Frontend** | http://localhost:3000 | Main shopping interface |
| **Backend API** | http://localhost:8000 | API server |
| **API Docs (Swagger)** | http://localhost:8000/docs | Interactive API documentation |
| **API Docs (ReDoc)** | http://localhost:8000/redoc | Alternative API documentation |

---

## 🎤 Voice Commands

### Adding Items to Cart

```text
"Add 2 medium blue t-shirts to my cart"
"I want 3 large running shoes"
"Put a black leather wallet in the basket"
"Add premium cotton t-shirt size XL"
"Buy wireless headphones"
"Get me 5 pairs of socks"
```

### Removing Items

```text
"Remove the last item"
"Delete the blue shirt from cart"
"Remove last item from my basket"
```

### Cart Management

```text
"Clear my cart"
"Empty the basket"
"Clear everything"
```

### Product Search

```text
"Find running shoes"
"Show me wallets"
"Search for wireless headphones"
```

---

## 🏗️ Project Structure

```
Deep Learning Project/
│
├── 📁 backend/                      # Python FastAPI Backend
│   ├── main.py                     # Main FastAPI application
│   ├── nlp_processor.py            # NLP engine for command processing
│   ├── start.py                    # Server startup script
│   ├── requirements.txt            # Python dependencies
│   ├── Dockerfile                  # Docker configuration
│   └── venv/                       # Virtual environment (auto-generated)
│
├── 📁 nlp-shopping-cart/           # Next.js Frontend
│   ├── 📁 src/
│   │   ├── 📁 app/                 # Next.js App Router
│   │   │   ├── page.tsx           # Main page component
│   │   │   ├── layout.tsx         # Root layout
│   │   │   └── globals.css        # Global styles
│   │   ├── 📁 components/          # React components
│   │   │   ├── Header.tsx         # Navigation header
│   │   │   ├── ProductCard.tsx    # Product display card
│   │   │   ├── CartItem.tsx       # Cart item component
│   │   │   └── VoiceRecorder.tsx  # Voice recognition component
│   │   └── 📁 data/
│   │       └── products.ts        # Product catalog
│   ├── package.json               # Node.js dependencies
│   ├── tailwind.config.js         # Tailwind configuration
│   ├── tsconfig.json              # TypeScript configuration
│   └── next.config.mjs            # Next.js configuration
│
├── start-project.sh                # Automated startup script
├── PROJECT_README.md               # Detailed project documentation
└── README.md                       # This file
```

---

## 🧠 NLP Processing Pipeline

### 1. Intent Classification

The system recognizes four main intents:

| Intent | Examples | Confidence Threshold |
|--------|----------|---------------------|
| **ADD_ITEM** | "add", "buy", "get", "purchase" | 0.7+ |
| **REMOVE_ITEM** | "remove", "delete", "take out" | 0.6+ |
| **CLEAR_CART** | "clear", "empty", "reset" | 0.8+ |
| **SEARCH_PRODUCT** | "find", "search", "show me" | 0.6+ |

### 2. Entity Extraction

The NLP engine extracts:

- **Quantity**: Numbers (1-99), words (one, two, three), phrases (a pair of)
- **Product Names**: Fuzzy matching with product catalog
- **Sizes**: Clothing (XS, S, M, L, XL, XXL), Shoes (7-12), Waist (28-42)
- **Colors**: Basic colors + variations (navy blue, dark red, etc.)
- **Prices**: $25.99, 30 dollars, for fifty bucks

### 3. Confidence Scoring

Each extraction includes a confidence score (0.0-1.0):
- **High (0.8-1.0)**: Very confident in interpretation
- **Medium (0.6-0.8)**: Reasonable confidence
- **Low (0.0-0.6)**: Uncertain, may need clarification

---

## 🛠️ Technology Stack

### Frontend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **Next.js** | 16.0.0 | React framework with App Router |
| **React** | 19.2.0 | UI component library |
| **TypeScript** | 5.0+ | Type-safe JavaScript |
| **Tailwind CSS** | 4.0 | Utility-first CSS framework |
| **Lucide React** | 0.548.0 | Icon library |
| **Web Speech API** | Native | Voice recognition |

### Backend Technologies

| Technology | Version | Purpose |
|------------|---------|---------|
| **FastAPI** | 0.104.1 | Modern Python web framework |
| **Uvicorn** | 0.24.0 | ASGI server |
| **Pydantic** | 2.5.0 | Data validation |
| **Python** | 3.8+ | Programming language |
| **HTTPX** | 0.25.2 | HTTP client |
| **Pytest** | 7.4.3 | Testing framework |

---

## 📊 API Documentation

### Core Endpoints

#### Process Voice Command
```http
POST /api/process-command
Content-Type: application/json

{
  "command": "add 2 blue shirts to cart"
}

Response:
{
  "action": "add",
  "item": {
    "name": "Premium Cotton T-Shirt",
    "price": 29.99,
    "quantity": 2,
    "color": "blue"
  },
  "message": "Added 2 blue Premium Cotton T-Shirt to cart",
  "confidence": 0.85
}
```

#### Get All Products
```http
GET /api/products

Response: Array of products with details
```

#### Search Products
```http
GET /api/search?q=shirt

Response: Filtered array of matching products
```

#### Get Product by ID
```http
GET /api/products/{product_id}

Response: Single product details
```

### Additional Endpoints

- `POST /api/analyze-command` - Detailed NLP analysis
- `GET /api/products/category/{category}` - Filter by category
- `GET /` - Health check endpoint

Visit http://localhost:8000/docs for interactive API documentation.

---

## 🎨 Customization

### Adding New Products

**Backend (`backend/main.py`):**
```python
PRODUCTS.append({
    "id": "new-product",
    "name": "New Product",
    "price": 49.99,
    "originalPrice": 59.99,
    "rating": 4.5,
    "reviews": 100,
    "category": "Electronics",
    "inStock": True,
    "colors": ["black", "white"],
    "sizes": ["M", "L"],
    "description": "Product description"
})
```

**Frontend (`nlp-shopping-cart/src/data/products.ts`):**
```typescript
export const products: Product[] = [
  // Add your product here
];
```

### Customizing Voice Commands

Edit `backend/nlp_processor.py`:

1. Add new intent patterns
2. Enhance entity extraction methods
3. Update product name mappings
4. Adjust confidence thresholds

### UI Customization

- **Colors**: Modify `nlp-shopping-cart/tailwind.config.js`
- **Components**: Edit files in `src/components/`
- **Styles**: Update Tailwind classes in component files

---

## 🐳 Docker Deployment

### Backend Container

```bash
cd backend
docker build -t nlp-shopping-backend .
docker run -p 8000:8000 nlp-shopping-backend
```

### Full Stack with Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'
services:
  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      - PYTHONUNBUFFERED=1
    
  frontend:
    build: ./nlp-shopping-cart
    ports:
      - "3000:3000"
    depends_on:
      - backend
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000
```

Run with: `docker-compose up`

---

## 🧪 Testing

### Backend Tests

```bash
cd backend
source venv/bin/activate

# Run all tests
pytest

# Test specific command
curl -X POST "http://localhost:8000/api/process-command" \
     -H "Content-Type: application/json" \
     -d '{"command": "add 2 blue shirts"}'
```

### Frontend Tests

```bash
cd nlp-shopping-cart

# Run linting
npm run lint

# Build for production
npm run build
```

### Manual Testing

1. Open http://localhost:3000
2. Click the microphone button (🎤)
3. Allow microphone permissions
4. Speak: "Add 2 medium blue t-shirts"
5. Verify item appears in cart

---

## 🔍 Troubleshooting

### Common Issues

#### ❌ Voice Recognition Not Working

**Solution:**
- Use Chrome (recommended) or Safari
- Allow microphone permissions in browser
- Check microphone is working in system settings
- HTTPS required in production (localhost works in dev)

#### ❌ Backend Connection Failed

**Solution:**
```bash
# Check if backend is running
curl http://localhost:8000/

# Restart backend
cd backend
source venv/bin/activate
python start.py
```

#### ❌ Frontend Compilation Error

**Solution:**
```bash
# Clear cache and reinstall
cd nlp-shopping-cart
rm -rf .next node_modules
npm install
npm run dev
```

#### ❌ Module Import Errors (Python)

**Solution:**
```bash
cd backend
source venv/bin/activate  # Activate venv first!
pip install --upgrade pip
pip install -r requirements.txt
```

#### ❌ Port Already in Use

**Solution:**
```bash
# Kill process on port 3000
lsof -ti:3000 | xargs kill -9

# Kill process on port 8000
lsof -ti:8000 | xargs kill -9
```

---

## 🚀 Performance Optimization

### Frontend Optimization

```bash
# Production build
npm run build
npm start  # Uses optimized build

# Analyze bundle size
npm run build -- --analyze
```

**Tips:**
- Enable image optimization
- Implement lazy loading for products
- Add Redis/CDN caching for API responses
- Use React Server Components where possible

### Backend Optimization

**Tips:**
- Add database (PostgreSQL/MongoDB) for products
- Implement Redis caching
- Use async database drivers
- Add rate limiting with slowapi
- Enable Gzip compression
- Deploy with multiple workers: `uvicorn main:app --workers 4`

---

## 📈 Future Enhancements

### Planned Features

- [ ] **User Authentication** - Login/signup with JWT
- [ ] **Persistent Carts** - Save cart across sessions
- [ ] **Payment Integration** - Stripe/PayPal checkout
- [ ] **Order History** - Track past purchases
- [ ] **Product Reviews** - User-generated ratings
- [ ] **Recommendations** - AI-powered suggestions
- [ ] **Multi-language** - i18n support
- [ ] **Voice Feedback** - Text-to-speech responses
- [ ] **Mobile App** - React Native version
- [ ] **Admin Dashboard** - Manage products and orders

### Advanced NLP Features

- [ ] **Conversational AI** - Multi-turn dialogues
- [ ] **Context Awareness** - Remember previous commands
- [ ] **Sentiment Analysis** - Understand user emotions
- [ ] **Product Comparisons** - "Compare product A vs B"
- [ ] **Natural Questions** - "What's the cheapest shirt?"
- [ ] **Voice-based Checkout** - Complete purchase via voice

---

## 🤝 Contributing

We welcome contributions! Here's how to get started:

### Steps to Contribute

1. **Fork** the repository
2. **Create** a feature branch
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make** your changes
4. **Add** tests if applicable
5. **Commit** with clear messages
   ```bash
   git commit -m "Add amazing feature"
   ```
6. **Push** to your branch
   ```bash
   git push origin feature/amazing-feature
   ```
7. **Open** a Pull Request

### Development Guidelines

- Follow existing code style and patterns
- Add comments for complex logic
- Update documentation for new features
- Write tests for new functionality
- Ensure all tests pass before submitting

---

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

### MIT License Summary

✅ Commercial use  
✅ Modification  
✅ Distribution  
✅ Private use  

---

## 🙏 Acknowledgments

Special thanks to:

- **FastAPI** team for the excellent Python framework
- **Vercel** for Next.js and deployment platform
- **Tailwind Labs** for the amazing CSS framework
- **Mozilla** and **Google** for Web Speech API
- **Lucide** team for beautiful icons
- **Open Source Community** for inspiration and tools

---

## 📞 Support & Contact

### Get Help

- 📖 **Documentation**: Check this README and `PROJECT_README.md`
- 🐛 **Bug Reports**: [Open an issue](https://github.com/your-repo/issues)
- 💡 **Feature Requests**: [Start a discussion](https://github.com/your-repo/discussions)
- 📧 **Email**: your-email@example.com

### Useful Links

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Next.js Documentation](https://nextjs.org/docs)
- [Web Speech API Guide](https://developer.mozilla.org/en-US/docs/Web/API/Web_Speech_API)
- [Tailwind CSS Docs](https://tailwindcss.com/docs)

---

<div align="center">

### ⭐ Star this repo if you find it helpful!

**Made with ❤️ using Next.js, React, FastAPI, and NLP**

*Happy Voice Shopping! 🛒🎤*

[⬆ Back to Top](#-nlp-shopping-cart---ai-powered-voice-shopping-platform)

</div>
