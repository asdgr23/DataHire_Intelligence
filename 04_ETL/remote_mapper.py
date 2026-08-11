def classify_remote(text):

    if not text:
        return "Unknown"


    text=text.lower()


    if "remote" in text:

        return "Remote"


    if "hybrid" in text:

        return "Hybrid"


    if "onsite" in text:

        return "Onsite"


    return "Unknown"