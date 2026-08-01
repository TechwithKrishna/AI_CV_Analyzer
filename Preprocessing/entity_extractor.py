import spacy


nlp = spacy.load(
    "en_core_web_sm"
)


def extract_entities(text):

    doc = nlp(text)


    data = {

        "person": [],

        "company": [],

        "education": []

    }


    for entity in doc.ents:


        if entity.label_ == "PERSON":

            data["person"].append(entity.text)


        elif entity.label_ == "ORG":

            data["company"].append(entity.text)


        elif entity.label_ == "GPE":

            data["education"].append(entity.text)


    return data