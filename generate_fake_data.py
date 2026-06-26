import random
import pandas as pd
from utils import DATA_DIR

random.seed(42)

TEMPLATES = {
    "hot_flashes": [
        "J'ai des bouffées de chaleur la nuit",
        "Pourquoi ai-je soudain très chaud",
        "Je transpire beaucoup pendant mon sommeil",
        "Comment calmer les sueurs nocturnes",
        "Les bouffées de chaleur sont-elles normales",
        "Je me réveille trempée la nuit",
    ],
    "sleep_issues": [
        "Je dors très mal depuis quelques mois",
        "Je me réveille souvent la nuit",
        "Est-ce que la ménopause peut causer l'insomnie",
        "Je suis fatiguée parce que je ne dors pas",
        "Comment améliorer mon sommeil",
        "Mes nuits sont très agitées",
    ],
    "mood_changes": [
        "Je suis plus anxieuse qu'avant",
        "Je pleure facilement et je ne comprends pas pourquoi",
        "Mon humeur change beaucoup",
        "Je me sens irritable",
        "La ménopause peut-elle affecter l'humeur",
        "Je me sens triste depuis quelque temps",
    ],
    "cycle_changes": [
        "Mes règles sont irrégulières",
        "Mon cycle change beaucoup",
        "Je saute des règles depuis plusieurs mois",
        "Est-ce normal d'avoir des règles différentes",
        "Mes règles arrivent sans prévenir",
        "Comment savoir si je suis en périménopause",
    ],
    "bone_health": [
        "Comment protéger mes os après la ménopause",
        "La ménopause augmente-t-elle le risque d'ostéoporose",
        "Dois-je penser au calcium",
        "La vitamine D est-elle importante",
        "Quels exercices sont bons pour les os",
        "Je veux prévenir les fractures",
    ],
    "heart_health": [
        "La ménopause influence-t-elle le coeur",
        "Dois-je surveiller mon cholestérol",
        "La tension artérielle change-t-elle",
        "Comment protéger mon coeur",
        "Le risque cardiovasculaire augmente-t-il",
        "Je veux améliorer ma santé cardiaque",
    ],
    "lifestyle": [
        "Que puis-je faire naturellement pour me sentir mieux",
        "Quels changements de vie peuvent aider",
        "L'alimentation peut-elle aider",
        "Le sport aide-t-il pendant la ménopause",
        "Comment gérer le stress",
        "Quelles habitudes sont utiles",
    ],
    "medical_help": [
        "Quand devrais-je consulter un médecin",
        "Quels symptômes sont inquiétants",
        "Est-ce que je dois prendre rendez-vous",
        "Quand faut-il demander de l'aide médicale",
        "Quels signes ne pas ignorer",
        "Je veux savoir quand consulter",
    ],
}

PREFIXES = ["", "bonjour, ", "question : ", "s'il te plaît, ", "j'aimerais savoir si ", "je veux comprendre : "]
SUFFIXES = ["", " merci", " depuis quelque temps", " est-ce normal", " que faire", " aujourd'hui"]

def generate_dataset(copies_per_template=18):
    rows = []
    for intent, examples in TEMPLATES.items():
        for example in examples:
            for _ in range(copies_per_template):
                text = random.choice(PREFIXES) + example + random.choice(SUFFIXES)
                rows.append({"question": text.strip(), "intent": intent})
    random.shuffle(rows)
    return pd.DataFrame(rows)

if __name__ == "__main__":
    df = generate_dataset()
    output = DATA_DIR / "menopause_questions_fake_dataset.csv"
    df.to_csv(output, index=False)
    print(f"Dataset créé : {output}")
    print(df.head())
    print(df["intent"].value_counts())
