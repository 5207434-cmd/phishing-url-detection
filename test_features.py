
from features.url_features import extract_features

url = "https://google.com"

features = extract_features(url)

print("URL:", url)
print("Extracted Features:")

for feature, value in features.items():
    print(f"{feature}: {value}")
