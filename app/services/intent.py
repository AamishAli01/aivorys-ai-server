# intent.py

history = []


def predict_intent(objects):
    """
    Simple intent prediction based on detected objects + history context
    """

    if not objects:
        return "idle"

    # 🧠 Store history
    history.extend(objects)

    # 👤 Human interaction intent
    if "person" in objects:
        return "User may want to interact with a person"

    # 📱 Phone-related intent
    if "phone" in objects or "cell phone" in objects:
        return "User may want to use phone"

    # 💻 Work-related intent
    if "laptop" in objects:
        return "User may want to work"

    # 👀 Default observation mode
    return "observation"