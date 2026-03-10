# ocr-backend

# for deployment 
docker build -t bill-sage-extractor:v1 .

# optional to run and debug
docker run -p 8002:8002 bill-sage-extractor:v1

# for pushing tagging and pushing to acr
docker tag bill-sage-extractor:v1 ttsivrpoc.azurecr.io/bill-sage-extractor:v1
docker push ttsivrpoc.azurecr.io/bill-sage-extractor:v1