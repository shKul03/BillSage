# ocr-backend

# for deployment 
docker build -t bill-sage-ocr-backend:v1 .

# optional to run and debug
docker run -p 8001:8001 bill-sage-ocr-backend:v1

# for pushing tagging and pushing to acr
docker tag bill-sage-ocr-backend:v1 ttsivrpoc.azurecr.io/bill-sage-ocr-backend:v1
docker push ttsivrpoc.azurecr.io/bill-sage-ocr-backend:v1