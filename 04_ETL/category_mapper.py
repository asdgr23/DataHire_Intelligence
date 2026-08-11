CATEGORY_MAP = {


"developer": "Software Development",
"engineer": "Software Development",
"programmer": "Software Development",

"data analyst": "Data Analytics",
"data scientist": "Data Science",
"machine learning": "AI",

"devops": "DevOps",

"designer": "Design",

"marketing": "Marketing",

"sales": "Sales"


}



def classify_category(text):

    if not text:
        return "Other"


    text=text.lower()


    for keyword,category in CATEGORY_MAP.items():

        if keyword in text:

            return category


    return "Other"