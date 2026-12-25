def diagnose(symptoms):
    result = {"Vata": 0, "Pitta": 0, "Kapha": 0}

    vata = ["dry skin", "anxiety", "constipation"]
    pitta = ["acidity", "anger", "burning sensation"]
    kapha = ["weight gain", "lethargy", "cold"]

    for s in symptoms:
        if s in vata:
            result["Vata"] += 1
        elif s in pitta:
            result["Pitta"] += 1
        elif s in kapha:
            result["Kapha"] += 1

    return max(result, key=result.get)


def get_explanation(dosha):
    explanations = {
        "Vata": {
            "cause": ["Stress", "Irregular diet"],
            "symptoms": ["Dry skin", "Anxiety", "Constipation"],
            "treatment": ["Oil massage", "Warm food"]
        },
        "Pitta": {
            "cause": ["Spicy food", "Heat"],
            "symptoms": ["Acidity", "Anger", "Burning sensation"],
            "treatment": ["Cooling diet", "Hydration"]
        },
        "Kapha": {
            "cause": ["Overeating", "Lack of exercise"],
            "symptoms": ["Weight gain", "Lethargy", "Cold"],
            "treatment": ["Exercise", "Light diet"]
        }
    }

    return explanations[dosha]