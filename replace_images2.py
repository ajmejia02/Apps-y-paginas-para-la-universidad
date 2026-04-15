import re

with open('index.html', 'r') as f:
    content = f.read()

# Working image URLs based on testing earlier
replacements = {
    "https://images.unsplash.com/photo-1608231387042-66d1773070f7?w=600&q=80": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600&q=80",
    "https://images.unsplash.com/photo-1606164340631-7e5e2444f888?w=600&q=80": "https://images.unsplash.com/photo-1514989940723-e8e51635b782?w=600&q=80",
    "https://images.unsplash.com/photo-1520257829551-7685e74c7d7c?w=600&q=80": "https://images.unsplash.com/photo-1518002171953-a080ee817e1f?w=600&q=80",
    "https://images.unsplash.com/photo-1595950653106-6c9ebd614d32?w=600&q=80": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=600&q=80",
    "https://images.unsplash.com/photo-1576566588026-40f54d1d9f6f?w=600&q=80": "https://images.unsplash.com/photo-1529374255404-311a2a4f1fd9?w=600&q=80",
    "https://images.unsplash.com/photo-1521498542818-6c071cf6f1e5?w=600&q=80": "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=600&q=80",
    "https://images.unsplash.com/photo-1586363101175-6895f6a34c4c?w=600&q=80": "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&q=80",
    "https://images.unsplash.com/photo-1521335629934-483d1e2e4b5f?w=600&q=80": "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&q=80",
    "https://images.unsplash.com/photo-1556906893-2d8fe7b1f5f1?w=600&q=80": "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=600&q=80",
    "https://images.unsplash.com/photo-1473968512647-3e44a9e7e9c2?w=600&q=80": "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=600&q=80",
    "https://images.unsplash.com/photo-1624232771331-245174485c38?w=600&q=80": "https://images.unsplash.com/photo-1624222247344-550fb60583dc?w=600&q=80",
    "https://images.unsplash.com/photo-1627123424574-181ce5171c98?w=600&q=80": "https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=600&q=80",
    "https://images.unsplash.com/photo-1559319657-3250d2a25e87?w=600&q=80": "https://images.unsplash.com/photo-1491637639811-60e2756cc1c7?w=600&q=80",
}

for old, new in replacements.items():
    content = content.replace(old, new)

with open('index.html', 'w') as f:
    f.write(content)
