# brain.py

from app.services.memory import store, recall
from app.services.danger import detect_danger
from app.services.navigation import navigate
from app.services.intent import predict_intent
from app.services.llm import chat


# ==============================
# 🧠 SCENE ANALYSIS ENGINE
# ==============================
def analyze_scene(objects: list):
    """
    Takes detected objects from YOLO and builds AI context
    """

    if objects is None:
        objects = []

    # 🧠 Save memory
    store(objects)

    # ⚠️ Danger detection
    danger = detect_danger(objects)

    # 🧭 Navigation suggestions
    navigation = navigate(objects)

    # 🧠 Load memory history
    memory = recall()

    # 🎯 Intent prediction (future upgrade)
    intent = predict_intent(objects)

    return {
        "objects": objects,
        "danger": danger,
        "navigation": navigation,
        "memory": memory,
        "intent": intent
    }


# ==============================
# 🤖 RESPONSE GENERATION ENGINE
# ==============================
def generate_response(context: dict, command: str):
    """
    Main AI brain logic (rule-based + LLM fallback)
    """

    objects = context.get("objects", [])
    memory = context.get("memory", [])
    danger = context.get("danger", None)

    command = (command or "").lower().strip()

    # ======================
    # 🚨 PRIORITY: DANGER
    # ======================
    if danger:
        return danger

    # ======================
    # 👁️ VISION QUERIES
    # ======================
    if any(word in command for word in ["what", "see", "seeing", "this"]):
        if objects:
            return f"I can see {', '.join(objects)}"
        return "I can see nothing clearly in the scene"

    # ======================
    # 🧠 MEMORY QUERY
    # ======================
    if "remember" in command or "memory" in command:
        if memory:
            return f"I remember {', '.join(memory)}"
        return "I don't have any stored memory yet"

    # ======================
    # 🧭 NAVIGATION QUERY
    # ======================
    if "where" in command or "direction" in command:
        nav = context.get("navigation")
        if nav:
            return nav
        return "No navigation data available"

    # ======================
    # 👤 PRESENCE QUERY
    # ======================
    if "who" in command or "anyone" in command:
        if objects:
            return f"There are {', '.join(objects)} present in the scene"
        return "I don't see any person or object clearly"

    # ======================
    # 🧠 INTENT QUERY
    # ======================
    if context.get("intent"):
        intent = context["intent"]
        return f"I think your intent is: {intent}"

    # ======================
    # 🤖 FALLBACK (LLM)
    # ======================
    try:
        return chat(command, context)
    except Exception as e:
        return "I'm having trouble thinking right now"