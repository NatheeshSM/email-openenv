# Email Automation OpenEnv

## API
- POST /reset
- POST /step
- GET /state

## Run locally
pip install -r requirements.txt
uvicorn app:app --host 0.0.0.0 --port 7860

## Inference
export API_BASE_URL=...
export MODEL_NAME=...
export HF_TOKEN=...

python inference.py