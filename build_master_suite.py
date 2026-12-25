# -*- coding: utf-8 -*-
"""Builds the Oral Pathology portal: python build_master_suite.py

This file holds only what is particular to the subject. Everything else is made by portal-core,
which is edited in the bds-vault repository.
"""

import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [BASE, os.path.join(BASE, "portal-core")]

from content.diagrams_data import FLASHCARDS, LAYMAN_ANALOGIES, generate_svg_schematic
from content.interactive_data import EXAM_RUBRIC_CRITERIA, SPOTTER_CARDS, VIVA_QUIZ
from portal_build import Portal, load_topics

# The content files, in the order the topics appear
TOPIC_FILES = """
    odontogenic_cysts_and_tumors salivary_and_neoplasms caries_and_developmental infections_blood_bone_forensic cheat_sheet
""".split()

# Read aloud in full by the Voice Walk
SPEECH = {
    "OKC": "Odontogenic Keratocyst", "KCOT": "Keratocystic Odontogenic Tumor", "CEOT": "Calcifying Epithelial Odontogenic Tumor",
    "AOT": "Adenomatoid Odontogenic Tumor", "OPMD": "Oral Potentially Malignant Disorders", "OSMF": "Oral Submucous Fibrosis",
    "OLP": "Oral Lichen Planus", "OSCC": "Oral Squamous Cell Carcinoma", "AI": "Amelogenesis Imperfecta", "DI": "Dentinogenesis Imperfecta",
    "DEJ": "Dentinoenamel Junction", "CEJ": "Cementoenamel Junction", "BMZ": "Basement Membrane Zone", "DIF": "Direct Immunofluorescence",
    "PAS": "Periodic Acid Schiff", "GMS": "Grocott Gomori Methenamine Silver", "REE": "Reduced Enamel Epithelium", "AdCC": "Adenoid Cystic Carcinoma",
    "MEC": "Mucoepidermoid Carcinoma", "OPN": "O P N", "STP": "S T P",
}

# Spotters: the microscope cards, then the picture questions with the right option as the answer
SPOTTERS = [{"title": s["title"], "clue": " ".join(s["features"]), "diagnosis": s["condition"], "viva_pearl": s["viva_tip"]} for s in SPOTTER_CARDS] + [
    {"title": "Which one?", "clue": q["question"], "diagnosis": q["options"][q["correct"]], "viva_pearl": q["explanation"]} for q in VIVA_QUIZ]

if __name__ == "__main__":
    Portal("pathology", BASE).build(
        load_topics(TOPIC_FILES), "Oral Pathology", EXAM_RUBRIC_CRITERIA,
        name="Pathology Pro", store_key="oral_pathology", search="Search lesions, signs, stains",
        analogies=LAYMAN_ANALOGIES, flashcards=FLASHCARDS, diagram=generate_svg_schematic, spotters=SPOTTERS, speech=SPEECH.items(),
    )
