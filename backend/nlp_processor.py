import re
import json
from typing import Dict, List, Tuple, Optional, Any
from dataclasses import dataclass
from enum import Enum

class Intent(Enum):
    ADD_ITEM = "add"
    REMOVE_ITEM = "remove"
    CLEAR_CART = "clear"
    SEARCH_PRODUCT = "search"
    UPDATE_QUANTITY = "update"
    UNKNOWN = "unknown"

@dataclass
class Entity:
    value: str
    confidence: float
    start: int
    end: int

@dataclass
class ExtractedEntities:
    quantity: Optional[int] = None
    price: Optional[float] = None
    size: Optional[str] = None
    color: Optional[str] = None
    product_name: Optional[str] = None
    brand: Optional[str] = None

class AdvancedNLPProcessor:
    def __init__(self):
        self.setup_patterns()
        self.setup_product_catalog()
        
    def setup_patterns(self):
        """Initialize regex patterns for entity extraction"""
        self.patterns = {
            'intent_add': [
                r'\b(add|put|place|include|insert|throw)\b.*\b(to|in|into)\b.*\b(cart|basket|bag)\b',
                r'\bi\s+(want|need|would\s+like)\b',
                r'\b(buy|purchase|get|order)\b',
                r'\badd\b.*\d+',  # "add 2 items"
            ],
            'intent_remove': [
                r'\b(remove|delete|take\s+out|eliminate|drop)\b',
                r'\bfrom\s+(cart|basket)\b',
                r'\bremove\s+the\b',
            ],
            'intent_clear': [
                r'\b(clear|empty|remove\s+all|delete\s+all)\b.*\b(cart|basket)\b',
                r'\bempty\s+(my\s+)?(cart|basket)\b',
            ],
            'intent_search': [
                r'\b(find|search|look\s+for|show\s+me|where\s+is)\b',
            ],
            'quantity': [
                r'\b(\d+)\s+(pieces?|items?|units?)\b',
                r'\b(\d+)\s+of\b',
                r'\b(\d+)\s+[a-zA-Z]+',  # "2 shirts"
                r'\b(one|two|three|four|five|six|seven|eight|nine|ten)\b',
            ],
            'price': [
                r'\$(\d+(?:\.\d{2})?)',
                r'\b(\d+(?:\.\d{2})?)\s*dollars?\b',
                r'\bfor\s+\$?(\d+(?:\.\d{2})?)\b',
                r'\bat\s+\$?(\d+(?:\.\d{2})?)\b',
            ],
            'size': [
                r'\b(extra\s+small|xs|small|s|medium|m|large|l|extra\s+large|xl|xxl|2xl|3xl)\b',
                r'\bsize\s+(xs|s|m|l|xl|xxl|\d+)\b',
                r'\b(\d{1,2})\s*(inch|inches|cm)?\b',  # shoe sizes
                r'\b(28|30|32|34|36|38|40|42)\b',  # waist sizes
            ],
            'color': [
                r'\b(red|blue|green|black|white|yellow|pink|purple|orange|gray|grey|brown|navy|maroon|turquoise|cyan|magenta|lime|olive|silver|gold|beige|tan|cream|ivory)\b',
                r'\b(dark|light|bright|pale)\s+(red|blue|green|black|white|yellow|pink|purple|orange|gray|grey|brown)\b',
            ],
            'material': [
                r'\b(cotton|polyester|wool|silk|leather|denim|canvas|nylon|spandex|linen)\b',
            ],
            'brand': [
                r'\b(nike|adidas|apple|samsung|sony|microsoft|amazon|google)\b',
            ]
        }
        
        # Number word mappings
        self.number_words = {
            'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5,
            'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10
        }
        
    def setup_product_catalog(self):
        """Setup product name mappings and synonyms"""
        self.product_synonyms = {
            'shirt': ['t-shirt', 'tshirt', 'tee', 'top', 'blouse'],
            'jeans': ['pants', 'trousers', 'denim', 'bottoms'],
            'shoes': ['sneakers', 'footwear', 'boots', 'sandals', 'heels'],
            'headphones': ['earphones', 'earbuds', 'headset'],
            'phone': ['smartphone', 'mobile', 'cell phone', 'iphone', 'android'],
            'case': ['cover', 'protector', 'shell'],
            'bag': ['backpack', 'purse', 'handbag', 'tote'],
            'watch': ['timepiece', 'smartwatch'],
            'socks': ['stockings', 'hosiery'],
            'jacket': ['coat', 'blazer', 'hoodie', 'cardigan'],
            'hat': ['cap', 'beanie', 'helmet'],
            'wallet': ['purse', 'billfold'],
        }
        
        # Product categories
        self.categories = {
            'clothing': ['shirt', 'jeans', 'jacket', 'dress', 'skirt', 'shorts', 'socks'],
            'electronics': ['phone', 'headphones', 'laptop', 'tablet', 'watch', 'mouse', 'keyboard'],
            'accessories': ['bag', 'wallet', 'belt', 'hat', 'sunglasses', 'jewelry'],
            'footwear': ['shoes', 'boots', 'sandals', 'sneakers']
        }

    def preprocess_text(self, text: str) -> str:
        """Clean and normalize input text"""
        # Convert to lowercase
        text = text.lower().strip()
        
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text)
        
        # Handle contractions
        contractions = {
            "i'd": "i would", "i'll": "i will", "i'm": "i am", "i've": "i have",
            "can't": "cannot", "won't": "will not", "don't": "do not",
            "isn't": "is not", "aren't": "are not", "wasn't": "was not"
        }
        
        for contraction, expansion in contractions.items():
            text = text.replace(contraction, expansion)
            
        return text

    def extract_intent(self, text: str) -> Tuple[Intent, float]:
        """Extract intent from text with confidence score"""
        text = self.preprocess_text(text)
        
        # Check for clear intent patterns
        for intent_type, patterns in self.patterns.items():
            if intent_type.startswith('intent_'):
                intent_name = intent_type.replace('intent_', '')
                for pattern in patterns:
                    if re.search(pattern, text, re.IGNORECASE):
                        confidence = 0.9 if len(re.findall(pattern, text, re.IGNORECASE)) > 0 else 0.7
                        return Intent(intent_name.upper()), confidence
        
        # Default intent based on keywords
        if any(word in text for word in ['add', 'buy', 'purchase', 'get', 'want', 'need']):
            return Intent.ADD_ITEM, 0.6
        elif any(word in text for word in ['remove', 'delete', 'take out']):
            return Intent.REMOVE_ITEM, 0.6
        elif any(word in text for word in ['clear', 'empty']):
            return Intent.CLEAR_CART, 0.6
        else:
            return Intent.ADD_ITEM, 0.3  # Default to add

    def extract_quantity(self, text: str) -> Tuple[Optional[int], float]:
        """Extract quantity with confidence"""
        text = self.preprocess_text(text)
        
        # Look for number words first
        for word, num in self.number_words.items():
            if word in text:
                return num, 0.8
        
        # Look for digits
        for pattern in self.patterns['quantity']:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    quantity = int(match.group(1))
                    return quantity, 0.9
                except (ValueError, IndexError):
                    continue
        
        # Look for standalone numbers
        numbers = re.findall(r'\b(\d+)\b', text)
        if numbers:
            try:
                # Take the first reasonable number (1-100)
                for num_str in numbers:
                    num = int(num_str)
                    if 1 <= num <= 100:
                        return num, 0.7
            except ValueError:
                pass
                
        return 1, 0.5  # Default quantity

    def extract_price(self, text: str) -> Tuple[Optional[float], float]:
        """Extract price with confidence"""
        text = self.preprocess_text(text)
        
        for pattern in self.patterns['price']:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                try:
                    price = float(match.group(1))
                    return price, 0.9
                except (ValueError, IndexError):
                    continue
                    
        return None, 0.0

    def extract_size(self, text: str) -> Tuple[Optional[str], float]:
        """Extract size with confidence"""
        text = self.preprocess_text(text)
        
        for pattern in self.patterns['size']:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                size = match.group(1).upper()
                # Normalize common sizes
                size_mapping = {
                    'EXTRA SMALL': 'XS', 'EXTRA LARGE': 'XL',
                    'SMALL': 'S', 'MEDIUM': 'M', 'LARGE': 'L'
                }
                size = size_mapping.get(size, size)
                return size, 0.8
                
        return None, 0.0

    def extract_color(self, text: str) -> Tuple[Optional[str], float]:
        """Extract color with confidence"""
        text = self.preprocess_text(text)
        
        for pattern in self.patterns['color']:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                color = match.group(0).strip().title()
                return color, 0.8
                
        return None, 0.0

    def extract_product_name(self, text: str) -> Tuple[Optional[str], float]:
        """Extract product name with fuzzy matching"""
        text = self.preprocess_text(text)
        
        # Direct product matching (you would load this from your product database)
        products = [
            "Premium Cotton T-Shirt", "Wireless Bluetooth Headphones", 
            "Slim Fit Jeans", "Smartphone Case", "Running Shoes",
            "Leather Wallet", "Cotton Socks (3-Pack)", "Laptop Backpack",
            "Hoodie Sweatshirt", "Wireless Mouse", "Baseball Cap", "Dress Shirt"
        ]
        
        # Check for exact matches first
        for product in products:
            if product.lower() in text:
                return product, 0.95
        
        # Check for partial matches using synonyms
        best_match = None
        best_confidence = 0.0
        
        for base_word, synonyms in self.product_synonyms.items():
            all_variants = [base_word] + synonyms
            
            for variant in all_variants:
                if variant in text:
                    # Find the best matching product
                    for product in products:
                        if base_word in product.lower():
                            confidence = 0.8 if variant == base_word else 0.7
                            if confidence > best_confidence:
                                best_match = product
                                best_confidence = confidence
        
        if best_match:
            return best_match, best_confidence
            
        # Fallback: extract potential product words
        words = text.split()
        product_words = []
        
        skip_words = {'add', 'put', 'to', 'in', 'the', 'a', 'an', 'my', 'cart', 'basket', 
                     'for', 'with', 'and', 'or', 'but', 'please', 'can', 'you', 'i', 
                     'want', 'need', 'would', 'like', 'buy', 'purchase'}
        
        for word in words:
            if (word not in skip_words and 
                not re.match(r'^\d+$', word) and 
                not word.startswith('$')):
                product_words.append(word)
        
        if product_words:
            return ' '.join(product_words).title(), 0.4
            
        return None, 0.0

    def extract_all_entities(self, text: str) -> ExtractedEntities:
        """Extract all entities from text"""
        quantity, _ = self.extract_quantity(text)
        price, _ = self.extract_price(text)
        size, _ = self.extract_size(text)
        color, _ = self.extract_color(text)
        product_name, _ = self.extract_product_name(text)
        
        return ExtractedEntities(
            quantity=quantity,
            price=price,
            size=size,
            color=color,
            product_name=product_name
        )

    def process_command(self, command: str) -> Dict[str, Any]:
        """Main processing function that returns structured data"""
        # Extract intent
        intent, intent_confidence = self.extract_intent(command)
        
        # Extract entities
        entities = self.extract_all_entities(command)
        
        # Build response
        result = {
            'intent': intent.value,
            'intent_confidence': intent_confidence,
            'entities': {
                'quantity': entities.quantity,
                'price': entities.price,
                'size': entities.size,
                'color': entities.color,
                'product_name': entities.product_name
            },
            'original_command': command,
            'processed_command': self.preprocess_text(command)
        }
        
        return result