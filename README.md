
# BigQuery to MongoDB - GKE One-Time Load

## Build Docker
docker build -t gcr.io/YOUR_PROJECT_ID/bq-to-mongo .
docker push gcr.io/YOUR_PROJECT_ID/bq-to-mongo

## Run Job
kubectl apply -f job.yaml

## Logs
kubectl logs job/bq-to-mongo-job
