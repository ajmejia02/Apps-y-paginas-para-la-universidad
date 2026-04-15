import urllib.request

urls = [
    "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600&q=80",
    "https://images.unsplash.com/photo-1514989940723-e8e51635b782?w=600&q=80",
    "https://images.unsplash.com/photo-1518002171953-a080ee817e1f?w=600&q=80",
    "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=600&q=80",
    "https://images.unsplash.com/photo-1529374255404-311a2a4f1fd9?w=600&q=80",
    "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=600&q=80",
    "https://images.unsplash.com/photo-1556821840-3a63f95609a7?w=600&q=80",
    "https://images.unsplash.com/photo-1576566588028-4147f3842f27?w=600&q=80",
    "https://images.unsplash.com/photo-1581655353564-df123a1eb820?w=600&q=80",
    "https://images.unsplash.com/photo-1512436991641-6745cdb1723f?w=600&q=80",
    "https://images.unsplash.com/photo-1624222247344-550fb60583dc?w=600&q=80",
    "https://images.unsplash.com/photo-1611591437281-460bfbe1220a?w=600&q=80",
    "https://images.unsplash.com/photo-1491637639811-60e2756cc1c7?w=600&q=80"
]

for url in urls:
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req)
        print(f"OK: {url}")
    except Exception as e:
        print(f"ERROR: {url} - {e}")
