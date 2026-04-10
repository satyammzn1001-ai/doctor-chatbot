def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! What problem are you facing?"

    elif "fever" in user_input:
        return "Since when do you have fever?"

    elif "yesterday" in user_input:
        return "Do you also have body pain?"

    elif "body pain" in user_input:
        return "It may be viral fever. Take rest and drink fluids."

    elif "cough" in user_input:
        return "Is it dry cough or with mucus?"

    elif "dry" in user_input:
        return "Do you also have sore throat?"

    elif "sore throat" in user_input:
        return "Take warm water and cough syrup."

    elif "cold" in user_input:
        return "Do you have sneezing?"

    elif "sneezing" in user_input:
        return "It looks like common cold."

    elif "headache" in user_input:
        return "Is it severe?"

    elif "severe" in user_input:
        return "Please rest and avoid screen."

    elif "stomach" in user_input:
        return "Did you eat outside food?"

    elif "yes" in user_input:
        return "It may be indigestion."

    elif "vomit" in user_input:
        return "Drink ORS and stay hydrated."

    elif "loose motion" in user_input:
        return "Take ORS immediately."

    elif "chest pain" in user_input:
        return "Please consult doctor immediately!"

    else:
        return "Please explain symptoms clearly."