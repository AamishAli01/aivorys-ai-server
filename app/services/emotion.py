try:
    from fer import FER

    # ✅ Better face detection (MTCNN enabled)
    detector = FER(mtcnn=True)

    def detect_emotion(frame):
        try:
            result = detector.top_emotion(frame)

            # 🧠 Safety check (FER may return None)
            if result is None:
                return ("neutral", 0.0)

            return result

        except Exception:
            return ("neutral", 0.0)

except Exception:
    # ⚠️ Fallback if FER is not installed or crashes
    def detect_emotion(frame):
        return ("neutral", 0.0)