#!/usr/bin/env bash
# One-time Google Cloud setup. Run it yourself in Cloud Shell, never in a drafting task.
# Safe to run again. Nothing is published until PUBLISH_ENABLED and API_PROJECT_AUDITED are both true.
#
#   PROJECT_ID=my-project GITHUB_REPO=owner/repo APPROVER_EMAIL=me@gmail.com \
#   YOUTUBE_CHANNEL_ID=UC... bash infra/setup.sh
set -euo pipefail
: "${PROJECT_ID:?}" "${GITHUB_REPO:?}" "${APPROVER_EMAIL:?}"
REGION=${REGION:-us-east1}
YOUTUBE_CHANNEL_ID=${YOUTUBE_CHANNEL_ID:-}
PUBLISH_ENABLED=${PUBLISH_ENABLED:-false}
API_PROJECT_AUDITED=${API_PROJECT_AUDITED:-false}
cd "$(dirname "$0")/.."

gcloud config set project "$PROJECT_ID" --quiet
NUM=$(gcloud projects describe "$PROJECT_ID" --format='value(projectNumber)')
BUNDLES="$PROJECT_ID-lld-bundles"; STATE="$PROJECT_ID-lld-state"
sa() { echo "$1@$PROJECT_ID.iam.gserviceaccount.com"; }

gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com \
  secretmanager.googleapis.com iap.googleapis.com iamcredentials.googleapis.com sts.googleapis.com \
  storage.googleapis.com youtube.googleapis.com

for b in "$BUNDLES" "$STATE"; do
  gcloud storage buckets describe "gs://$b" >/dev/null 2>&1 || gcloud storage buckets create "gs://$b" \
    --location="$REGION" --uniform-bucket-level-access --public-access-prevention
done
# Old videos are deleted after 60 days to stay near the free storage limit. Decisions are kept.
echo '{"rule":[{"action":{"type":"Delete"},"condition":{"age":60}}]}' > /tmp/life.json
gcloud storage buckets update "gs://$BUNDLES" --lifecycle-file=/tmp/life.json

for s in lld-renderer lld-reviewer lld-publisher; do
  gcloud iam service-accounts describe "$(sa $s)" >/dev/null 2>&1 || gcloud iam service-accounts create $s
done
grant() { gcloud storage buckets add-iam-policy-binding "gs://$1" --member="serviceAccount:$(sa "$2")" --role="$3" >/dev/null; }
# The renderer can add new files but can't read, replace or delete any, and can't touch decisions.
grant "$BUNDLES" lld-renderer roles/storage.objectCreator
grant "$BUNDLES" lld-reviewer roles/storage.objectViewer
grant "$BUNDLES" lld-publisher roles/storage.objectViewer
# The review page can add a decision but never change one.
grant "$STATE" lld-reviewer roles/storage.objectCreator
grant "$STATE" lld-reviewer roles/storage.objectViewer
grant "$STATE" lld-publisher roles/storage.objectUser

# Only the publisher can read the YouTube sign-in.
gcloud secrets describe youtube-oauth >/dev/null 2>&1 || {
  gcloud secrets create youtube-oauth --replication-policy=automatic
  printf '{}' | gcloud secrets versions add youtube-oauth --data-file=-
}
gcloud secrets add-iam-policy-binding youtube-oauth --member="serviceAccount:$(sa lld-publisher)" \
  --role=roles/secretmanager.secretAccessor >/dev/null

# GitHub Actions signs in without a stored key, only from this repo's episode branches.
COND="assertion.repository=='$GITHUB_REPO' && assertion.ref.startsWith('refs/heads/claude/episode-')"
MAP='google.subject=assertion.sub,attribute.repository=assertion.repository'
gcloud iam workload-identity-pools describe github --location=global >/dev/null 2>&1 ||
  gcloud iam workload-identity-pools create github --location=global
if gcloud iam workload-identity-pools providers describe github --location=global --workload-identity-pool=github >/dev/null 2>&1
then verb=update-oidc; else verb=create-oidc; fi
gcloud iam workload-identity-pools providers $verb github --location=global --workload-identity-pool=github \
  --issuer-uri=https://token.actions.githubusercontent.com --attribute-mapping="$MAP" --attribute-condition="$COND"
gcloud iam service-accounts add-iam-policy-binding "$(sa lld-renderer)" --role=roles/iam.workloadIdentityUser \
  --member="principalSet://iam.googleapis.com/projects/$NUM/locations/global/workloadIdentityPools/github/attribute.repository/$GITHUB_REPO" >/dev/null

gcloud artifacts repositories describe lld --location="$REGION" >/dev/null 2>&1 ||
  gcloud artifacts repositories create lld --repository-format=docker --location="$REGION"
IMAGE="$REGION-docker.pkg.dev/$PROJECT_ID/lld/publisher"
gcloud builds submit publisher --tag "$IMAGE"

COMMON="BUNDLE_BUCKET=$BUNDLES,STATE_BUCKET=$STATE,APPROVER_EMAIL=$APPROVER_EMAIL"
gcloud run jobs deploy lld-publisher --image="$IMAGE" --region="$REGION" --service-account="$(sa lld-publisher)" \
  --command=python --args=job.py --max-retries=0 --task-timeout=30m --memory=1Gi \
  --set-secrets=YOUTUBE_OAUTH=youtube-oauth:latest \
  --set-env-vars="$COMMON,YOUTUBE_CHANNEL_ID=$YOUTUBE_CHANNEL_ID,PUBLISH_ENABLED=$PUBLISH_ENABLED,API_PROJECT_AUDITED=$API_PROJECT_AUDITED"
gcloud run jobs add-iam-policy-binding lld-publisher --region="$REGION" \
  --member="serviceAccount:$(sa lld-reviewer)" --role=roles/run.invoker >/dev/null

gcloud run deploy lld-review --image="$IMAGE" --region="$REGION" --service-account="$(sa lld-reviewer)" \
  --no-allow-unauthenticated --iap --max-instances=2 --memory=1Gi \
  --set-env-vars="$COMMON,IAP_AUDIENCE=/projects/$NUM/locations/$REGION/services/lld-review,PUBLISH_JOB=projects/$PROJECT_ID/locations/$REGION/jobs/lld-publisher"
gcloud run services add-iam-policy-binding lld-review --region="$REGION" \
  --member="serviceAccount:service-$NUM@gcp-sa-iap.iam.gserviceaccount.com" --role=roles/run.invoker >/dev/null

cat <<OUT

Done. Add these as GitHub repository VARIABLES (none is secret):
  GCP_PROVIDER  projects/$NUM/locations/global/workloadIdentityPools/github/providers/github
  GCP_RENDERER  $(sa lld-renderer)
  BUNDLE_BUCKET $BUNDLES
  REVIEW_URL    $(gcloud run services describe lld-review --region="$REGION" --format='value(status.url)')
Publishing enabled: $PUBLISH_ENABLED. API project audited: $API_PROJECT_AUDITED.
OUT
