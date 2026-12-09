PRODUCTS = [
    {
        "id": 1,
        "name": "HUAWEI FreeBuds Pro 5 Wireless Charging",
        "price": 1000.00,
        "description": "Noise cancellation with dual-engine AI processing",
        "image": "headphones.jpg",
    },
    {
        "id": 2,
        "name": "Razer Keyboard DeathStalker V2",
        "price": 1200.00,
        "description": "Low-Profile RGB Optical Gaming Keyboard",
        "image": "keyboard.jpg",
    },
    {
        "id": 3,
        "name": "Razer Mouse Viper V4 Pro",
        "price": 1150.00,
        "description": "Ultra-lightweight Wireless Symmetrical Esports Gaming Mouse",
        "image": "mouse.jpg",
    },
    {
        "id": 4,
        "name": "Monitor Gaming LED IPS LENOVO Legion R27s",
        "price": 1250.00,
        "description": "27\", Full HD, 144Hz, HDR10, black",
        "image": "monitor.jpg",
    },
    {
        "id": 5,
        "name": "SSD Kingston NV3, 1TB",
        "price": 700.00,
        "description": "Solid State Drive, PCIe 4.0 NVMe, M.2.",
        "image": "ssd.jpg",
    },
    {
        "id": 6,
        "name": "Webcam LOGITECH HD Pro C920",
        "price": 500.00,
        "description": "Full HD 1080p, black",
        "image": "webcam.jpg",
    },
]


def get_product_by_id(product_id):
    for p in PRODUCTS:
        if p["id"] == product_id:
            return p
    return None
