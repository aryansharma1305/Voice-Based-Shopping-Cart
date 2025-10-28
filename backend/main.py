from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
import re
import json
from datetime import datetime
import uvicorn

app = FastAPI(title="NLP Shopping Cart API", version="1.0.0")

# CORS middleware to allow frontend connections
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models
class CartItem(BaseModel):
    name: str
    price: float
    quantity: int
    size: Optional[str] = None
    color: Optional[str] = None

class CommandRequest(BaseModel):
    command: str

class CommandResponse(BaseModel):
    action: str
    item: Optional[CartItem] = None
    itemId: Optional[str] = None
    message: str
    confidence: float = 0.0

class Product(BaseModel):
    id: str
    name: str
    price: float
    originalPrice: Optional[float] = None
    rating: float
    reviews: int
    category: str
    inStock: bool
    colors: Optional[List[str]] = None
    sizes: Optional[List[str]] = None
    description: str

# Product catalog
PRODUCTS = [
    {
        "id": "1",
        "name": "Premium Cotton T-Shirt",
        "price": 24.99,
        "originalPrice": 34.99,
        "rating": 4.5,
        "reviews": 128,
        "category": "Clothing",
        "inStock": True,
        "colors": ["black", "white", "blue", "red", "green"],
        "sizes": ["XS", "S", "M", "L", "XL", "XXL"],
        "description": "Comfortable premium cotton t-shirt perfect for everyday wear"
    },
    {
        "id": "2",
        "name": "Wireless Bluetooth Headphones",
        "price": 89.99,
        "originalPrice": 129.99,
        "rating": 4.8,
        "reviews": 256,
        "category": "Electronics",
        "inStock": True,
        "colors": ["black", "white", "blue"],
        "description": "High-quality wireless headphones with noise cancellation"
    },
    {
        "id": "3",
        "name": "Slim Fit Jeans",
        "price": 59.99,
        "originalPrice": 79.99,
        "rating": 4.3,
        "reviews": 89,
        "category": "Clothing",
        "inStock": True,
        "colors": ["blue", "black", "gray"],
        "sizes": ["28", "30", "32", "34", "36", "38"],
        "description": "Modern slim fit jeans made from premium denim"
    },
    {
        "id": "4",
        "name": "Smartphone Case",
        "price": 19.99,
        "rating": 4.2,
        "reviews": 45,
        "category": "Accessories",
        "inStock": True,
        "colors": ["clear", "black", "blue", "pink"],
        "description": "Protective smartphone case with drop protection"
    },
    {
        "id": "5",
        "name": "Running Shoes",
        "price": 119.99,
        "originalPrice": 149.99,
        "rating": 4.7,
        "reviews": 312,
        "category": "Footwear",
        "inStock": True,
        "colors": ["white", "black", "blue", "red"],
        "sizes": ["7", "8", "9", "10", "11", "12"],
        "description": "Comfortable running shoes with advanced cushioning"
    },
    {
        "id": "6",
        "name": "Leather Wallet",
        "price": 39.99,
        "originalPrice": 59.99,
        "rating": 4.4,
        "reviews": 67,
        "category": "Accessories",
        "inStock": False,
        "colors": ["brown", "black"],
        "description": "Premium leather wallet with RFID protection"
    },
    {
        "id": "7",
        "name": "Cotton Socks (3-Pack)",
        "price": 12.99,
        "rating": 4.1,
        "reviews": 234,
        "category": "Clothing",
        "inStock": True,
        "colors": ["white", "black", "gray"],
        "sizes": ["S", "M", "L"],
        "description": "Comfortable cotton socks, pack of 3"
    },
    {
        "id": "8",
        "name": "Laptop Backpack",
        "price": 49.99,
        "originalPrice": 69.99,
        "rating": 4.6,
        "reviews": 156,
        "category": "Accessories",
        "inStock": True,
        "colors": ["black", "gray", "blue"],
        "description": "Durable laptop backpack with multiple compartments"
    }
]

class NLPProcessor:
    def __init__(self):
        # Intent patterns
        self.intent_patterns = {
            'add': [
                r'\b(add|put|include|insert|place)\b',
                r'\bto\s+(cart|basket)\b',
                r'\bi\s+want\b',
                r'\bi\s+need\b'
            ],
            'remove': [
                r'\b(remove|delete|take\s+out|eliminate)\b',
                r'\bfrom\s+(cart|basket)\b'
            ],
            'clear': [
                r'\b(clear|empty|remove\s+all)\b',
                r'\b(cart|basket)\b'
            ],
            'search': [
                r'\b(find|search|look\s+for|show\s+me)\b'
            ]
        }
        
        # Entity patterns
        self.entity_patterns = {
            'quantity': r'\b(\d+)\b',
            'price': r'\$?(\d+(?:\.\d{2})?)',
            'size': r'\b(xs|small|s|medium|m|large|l|xl|xxl|extra\s+large|\d+)\b',
            'color': r'\b(red|blue|green|black|white|yellow|pink|purple|orange|gray|grey|brown|navy|clear|silver)\b'
        }
        
        # Product name mappings
        self.product_mappings = {
            'shirt': ['Premium Cotton T-Shirt', 't-shirt', 'tshirt', 'cotton shirt'],
            'headphones': ['Wireless Bluetooth Headphones', 'headphone', 'earphones'],
            'jeans': ['Slim Fit Jeans', 'pants', 'denim'],
            'case': ['Smartphone Case', 'phone case', 'mobile case'],
            'shoes': ['Running Shoes', 'sneakers', 'footwear'],
            'wallet': ['Leather Wallet'],
            'socks': ['Cotton Socks (3-Pack)'],
            'backpack': ['Laptop Backpack', 'bag'],
            'hoodie': ['Hoodie Sweatshirt', 'sweatshirt'],
            'mouse': ['Wireless Mouse'],
            'cap': ['Baseball Cap', 'hat'],
            'dress shirt': ['Dress Shirt']
        }

    def classify_intent(self, command: str) -> tuple:
        """Classify the intent of the command"""
        command_lower = command.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, command_lower):
                    confidence = 0.8 if intent in ['add', 'remove'] else 0.9
                    return intent, confidence
        
        # Default to add if no clear intent
        return 'add', 0.5

    def extract_entities(self, command: str) -> dict:
        """Extract entities from the command"""
        entities = {}
        command_lower = command.lower()
        
        # Extract quantity
        quantity_match = re.search(self.entity_patterns['quantity'], command_lower)
        entities['quantity'] = int(quantity_match.group(1)) if quantity_match else 1
        
        # Extract price
        price_match = re.search(self.entity_patterns['price'], command_lower)
        entities['price'] = float(price_match.group(1)) if price_match else None
        
        # Extract size
        size_match = re.search(self.entity_patterns['size'], command_lower)
        entities['size'] = size_match.group(1) if size_match else None
        
        # Extract color
        color_match = re.search(self.entity_patterns['color'], command_lower)
        entities['color'] = color_match.group(1) if color_match else None
        
        return entities

    def classify_intent(self, command: str) -> tuple[str, float]:
        """Classify the intent of the command"""
        command_lower = command.lower()
        
        for intent, patterns in self.intent_patterns.items():
            for pattern in patterns:
                if re.search(pattern, command_lower):
                    confidence = 0.8 if intent in ['add', 'remove'] else 0.9
                    return intent, confidence
        
        # Default to add if no clear intent
        return 'add', 0.5

    def extract_entities(self, command: str) -> Dict[str, Any]:
        """Extract entities from the command"""
        entities = {}
        command_lower = command.lower()
        
        # Extract quantity
        quantity_match = re.search(self.entity_patterns['quantity'], command_lower)
        entities['quantity'] = int(quantity_match.group(1)) if quantity_match else 1
        
        # Extract price
        price_match = re.search(self.entity_patterns['price'], command_lower)
        entities['price'] = float(price_match.group(1)) if price_match else None
        
        # Extract size
        size_match = re.search(self.entity_patterns['size'], command_lower)
        entities['size'] = size_match.group(1) if size_match else None
        
        # Extract color
        color_match = re.search(self.entity_patterns['color'], command_lower)
        entities['color'] = color_match.group(1) if color_match else None
        
        return entities

    def extract_product_name(self, command: str) -> tuple:
        """Extract and match product name"""
        command_lower = command.lower()
        
        # Direct product name matching
        for product in PRODUCTS:
            product_name_lower = product['name'].lower()
            if product_name_lower in command_lower:
                return product['name'], 0.95
        
        # Fuzzy matching using mappings
        for key, variations in self.product_mappings.items():
            for variation in variations:
                if variation.lower() in command_lower:
                    # Find the actual product
                    for product in PRODUCTS:
                        if key in product['name'].lower() or variation.lower() in product['name'].lower():
                            return product['name'], 0.8
        
        # Keyword-based matching
        if any(word in command_lower for word in ['shirt', 't-shirt', 'tshirt']):
            return 'Premium Cotton T-Shirt', 0.7
        elif any(word in command_lower for word in ['headphones', 'headphone']):
            return 'Wireless Bluetooth Headphones', 0.7
        elif 'jeans' in command_lower:
            return 'Slim Fit Jeans', 0.7
        elif any(word in command_lower for word in ['shoes', 'sneakers']):
            return 'Running Shoes', 0.7
        elif 'socks' in command_lower:
            return 'Cotton Socks (3-Pack)', 0.7
        
        return 'Unknown Product', 0.3

    def process_command(self, command: str) -> CommandResponse:
        """Main processing function"""
        # Classify intent
        intent, intent_confidence = self.classify_intent(command)
        
        if intent == 'clear':
            return CommandResponse(
                action='clear',
                message='Cart cleared successfully',
                confidence=intent_confidence
            )
        
        if intent == 'remove':
            return CommandResponse(
                action='remove',
                itemId='last',
                message='Removed item from cart',
                confidence=intent_confidence
            )
        
        if intent == 'add':
            # Extract entities
            entities = self.extract_entities(command)
            
            # Extract product name
            product_name, product_confidence = self.extract_product_name(command)
            
            # Find product in catalog
            product = None
            for p in PRODUCTS:
                if p['name'] == product_name:
                    product = p
                    break
            
            if product:
                price = entities.get('price') or product['price']
            else:
                price = entities.get('price') or 25.00
            
            item = CartItem(
                name=product_name,
                price=price,
                quantity=entities['quantity'],
                size=entities.get('size'),
                color=entities.get('color')
            )
            
            overall_confidence = (intent_confidence + product_confidence) / 2
            
            return CommandResponse(
                action='add',
                item=item,
                message=f"Added {item.quantity} {item.name}{'s' if item.quantity > 1 else ''} to cart",
                confidence=overall_confidence
            )
        
        return CommandResponse(
            action='unknown',
            message="Sorry, I couldn't understand that command",
            confidence=0.1
        )

# Initialize NLP processor
nlp_processor = NLPProcessor()

# API Routes
@app.get("/")
async def root():
    return {"message": "NLP Shopping Cart API", "version": "1.0.0"}

@app.post("/api/process-command", response_model=CommandResponse)
async def process_command(request: CommandRequest):
    """Process voice command and return structured response"""
    try:
        result = nlp_processor.process_command(request.command)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing command: {str(e)}")

@app.get("/api/products", response_model=List[Dict])
async def get_products():
    """Get all products"""
    return PRODUCTS

@app.get("/api/products/{product_id}")
async def get_product(product_id: str):
    """Get specific product by ID"""
    for product in PRODUCTS:
        if product['id'] == product_id:
            return product
    raise HTTPException(status_code=404, detail="Product not found")

@app.get("/api/products/category/{category}")
async def get_products_by_category(category: str):
    """Get products by category"""
    filtered_products = [p for p in PRODUCTS if p['category'].lower() == category.lower()]
    return filtered_products

@app.get("/api/search")
async def search_products(q: str):
    """Search products by name or description"""
    query = q.lower()
    results = []
    
    for product in PRODUCTS:
        if (query in product['name'].lower() or 
            query in product['description'].lower() or 
            query in product['category'].lower()):
            results.append(product)
    
    return results

@app.post("/api/analyze-command")
async def analyze_command(request: CommandRequest):
    """Analyze command and return detailed breakdown"""
    intent, intent_confidence = nlp_processor.classify_intent(request.command)
    entities = nlp_processor.extract_entities(request.command)
    product_name, product_confidence = nlp_processor.extract_product_name(request.command)
    
    return {
        "command": request.command,
        "intent": intent,
        "intent_confidence": intent_confidence,
        "entities": entities,
        "product_name": product_name,
        "product_confidence": product_confidence,
        "timestamp": datetime.now().isoformat()
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)