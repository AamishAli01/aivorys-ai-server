def navigate(objects):
    """
    Simple navigation guidance based on detected objects
    """

    if not objects:
        return None

    # 🚶 Human detection (highest priority)
    if "person" in objects:
        return "Person is in front of you"

    # 🪑 Furniture guidance
    if "chair" in objects:
        return "Chair is slightly to your left"

    # 🚗 Vehicle safety
    if "car" in objects:
        return "Car detected ahead, keep distance"

    # 📱 Device awareness
    if "cell phone" in objects or "phone" in objects:
        return "Phone is nearby"

    # 🧭 default navigation state
    return "Path is clear"