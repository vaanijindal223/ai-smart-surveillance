import json
import shutil
import os
from datetime import datetime


INPUT_IMAGE = "ai_module/sample.jpg"
OUTPUT_DIR = "shared"

os.makedirs(OUTPUT_DIR, exist_ok=True)


def main():

    if not os.path.exists(INPUT_IMAGE):
        print("❌ sample.jpg not found in ai_module/")
        return

    output_image = os.path.join(OUTPUT_DIR, "incident.jpg")
    shutil.copy(INPUT_IMAGE, output_image)

    incident = {
        "incident_id": f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "timestamp": datetime.now().isoformat(),
        "type": "Suspicious Activity",
        "location": "Camera-1",
        "image": "incident.jpg",
        "status": "Detected"
    }

    output_json = os.path.join(OUTPUT_DIR, "incident.json")

    with open(output_json, "w") as f:
        json.dump(incident, f, indent=4)

    print("✅ Incident generated")


if __name__ == "__main__":
    main()
