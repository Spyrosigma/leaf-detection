from inference_sdk import InferenceHTTPClient
import supervision as sv
import cv2
from datetime import datetime
import os
from dotenv import load_dotenv
from remedy import get_remedy

load_dotenv()

ROBOFLOW_API_URL = os.getenv("ROBOFLOW_URL")
ROBOFLOW_API_KEY = os.getenv("ROBOFLOW_API_KEY")

def infer(image_path: str):
    CLIENT = InferenceHTTPClient(
        api_url=ROBOFLOW_API_URL,
        api_key=ROBOFLOW_API_KEY
    )

    image = cv2.imread(image_path)

    result = CLIENT.infer(image_path, model_id="disease-detection-0slun/9")
    print(result)

    detections = sv.Detections.from_inference(result)

    box_annotator = sv.BoxAnnotator()
    label_annotator = sv.LabelAnnotator()

    annotated_image = box_annotator.annotate(scene=image.copy(), detections=detections)
    annotated_image = label_annotator.annotate(scene=annotated_image, detections=detections)

    os.makedirs("output", exist_ok=True)
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    output_path = f"output/disease_detection_{timestamp}.jpg"
    cv2.imwrite(output_path, annotated_image)
    print(f"Annotated image saved to: {output_path}")
    
    # Get remedy using Groq
    print("Getting remedy from Groq...")
    remedy = get_remedy(output_path)
    print(f"Remedy: {remedy}")
    
    return output_path, result, remedy