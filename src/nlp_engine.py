import spacy

class DocumentAuditor:
    def __init__(self):
        # Load the model we added to uv earlier
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            raise ImportError("spaCy model 'en_core_web_sm' not found. Run 'uv add ...' first.")

    def audit(self, text: str):
        doc = self.nlp(text)
        
        # Extract Entities (Organizations, Dates, Money)
        entities = [{"text": ent.text, "label": ent.label_} for ent in doc.ents]
        
        # Extract "Action Items" based on sentence structure
        actions = [sent.text.strip() for sent in doc.sents if any(token.pos_ == "VERB" for token in sent)]
        
        return {
            "entity_count": len(entities),
            "entities": entities,
            "action_items": actions,
            "summary": f"Processed {len(doc)} tokens."
        }