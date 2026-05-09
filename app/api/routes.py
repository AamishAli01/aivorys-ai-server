from fastapi import APIRouter, UploadFile, Form
import cv2
import numpy as np

from app.services.detection import detect_objects
from app.services.brain import (
    analyze_scene,
    generate_response
)

router = APIRouter()


# =========================
# ROOT
# =========================
@router.get("/")
def home():

    return {
        "status": "Aamish AI Server Running"
    }


# =========================
# DETECT
# =========================
@router.post("/detect")
async def detect(
    file: UploadFile,
    text: str = Form(default="")
):

    try:

        img_bytes = await file.read()

        nparr = np.frombuffer(
            img_bytes,
            np.uint8
        )

        frame = cv2.imdecode(
            nparr,
            cv2.IMREAD_COLOR
        )

        # 👁️ Detection
        objects, boxes = detect_objects(frame)

        # 🧠 AI Brain
        scene = analyze_scene(objects)

        # 🤖 Response
        response = generate_response(
            scene,
            text
        )

        return {
            "success": True,
            "objects": objects,
            "boxes": boxes,
            "danger": scene["danger"],
            "navigation": scene["navigation"],
            "memory": scene["memory"],
            "response": response
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }