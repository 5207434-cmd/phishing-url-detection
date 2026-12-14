
from features.url_features import extract_features

test_urls = [
    "http://google.com",
    "https://google.com",
    "https://www.google.com",
    "https://example.com",
]

for url in test_urls:
    print(f"\nURL: {url}")

    features = extract_features(url)

    for name, value in features.items():
        print(f"{name}: {value}")
