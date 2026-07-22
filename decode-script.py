import os
import json
import base64

# Paths
RESPONSE_JSON_FILE = "response.json"   # save API response here
OUTPUT_DIR = "decoded_files"

# Create output directory if it doesn't exist
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load response.json
with open(RESPONSE_JSON_FILE, "r") as f:
    response_data = json.load(f)


def save_file(filename, b64_data):
    file_path = os.path.join(OUTPUT_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(base64.b64decode(b64_data))
    print(f"Saved: {file_path}")


# -------- CASE 1: Your CURRENT response format --------
# {
#   "report_1_docx": "<base64>",
#   "report_1_pdf": "<base64>"
# }

if isinstance(response_data, dict) and "files" not in response_data:
    for key, b64_data in response_data.items():
        if not b64_data:
            continue

        # Infer extension from key
        if key.endswith("_docx"):
            ext = "docx"
        elif key.endswith("_pdf"):
            ext = "pdf"
        else:
            ext = "bin"

        filename = f"{key}.{ext}"
        save_file(filename, b64_data)


# -------- CASE 2: RECOMMENDED response format --------
# {
#   "files": [
#       {"filename": "Technical_Risk_Assessment.pdf", "data": "<base64>"}
#   ]
# }

elif "files" in response_data:
    for file_obj in response_data["files"]:
        filename = file_obj["filename"]
        b64_data = file_obj["data"]
        save_file(filename, b64_data)
