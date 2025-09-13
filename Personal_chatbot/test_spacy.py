import spacy

nlp = spacy.load("en_core_web_sm")
doc = nlp("Hello, I am learning how to build a chatbot.")

for token in doc:
    print(token.text, token.pos_)
