def detect_danger(objects):
    if "knife" in objects:
        return "⚠️ Warning! Sharp object (knife) detected"

    if "fire" in objects:
        return "🔥 Danger! Fire detected! Stay away"

    if "car" in objects:
        return "🚗 Careful! Vehicle nearby"

    return None