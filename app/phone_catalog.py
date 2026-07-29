# phone_catalog.py
import os
from dotenv import load_dotenv

load_dotenv()
API_BASE_URL = os.environ.get("API_BASE_URL", "http://127.0.0.1:5000")

PHONES = [
    {
        "id": "P001",
        "name": "Nova X12",
        "price": 45000,
        "stock": 12,
        "specs": "6.5 inch AMOLED display, 8GB RAM, 128GB storage, "
                 "50MP triple camera, 5000mAh battery, 5G support.",
        "category": "Mid-range",
        "image_url": f"{API_BASE_URL}/api/image/P001"
    },
    {
        "id": "P002",
        "name": "Nova X12 Pro",
        "price": 68000,
        "stock": 5,
        "specs": "6.7 inch AMOLED 120Hz display, 12GB RAM, 256GB storage, "
                 "108MP quad camera, 5500mAh battery, 5G support, "
                 "wireless charging.",
        "category": "Flagship",
        "image_url": f"{API_BASE_URL}/api/image/P002"
    },
    {
        "id": "P003",
        "name": "Orbit Lite",
        "price": 22000,
        "stock": 30,
        "specs": "6.1 inch LCD display, 4GB RAM, 64GB storage, "
                 "13MP dual camera, 4000mAh battery, 4G only.",
        "category": "Budget",
        "image_url": f"{API_BASE_URL}/api/image/P003"
    },
]

FAQ = [
    {
        "id": "F001",
        "question": "What is your return policy?",
        "answer": "You can return any phone within 7 days of delivery if "
                   "unused and in original packaging, for a full refund."
    },
    {
        "id": "F002",
        "question": "Do you offer warranty?",
        "answer": "All phones come with a 1-year manufacturer warranty "
                   "covering hardware defects, not physical or water damage."
    },
    {
        "id": "F003",
        "question": "What payment methods are accepted?",
        "answer": "We accept M-Pesa, credit/debit cards, and bank transfer. "
                   "Cash on delivery is available in select cities."
    },
    {
        "id": "F004",
        "question": "How long does delivery take?",
        "answer": "Delivery within Nairobi takes 1-2 business days. "
                   "Other regions take 3-5 business days."
    },
]