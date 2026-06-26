RESPONSES = {
    "hot_flashes": (
        "Les bouffées de chaleur et sueurs nocturnes sont fréquentes pendant la périménopause et la ménopause. "
        "Des mesures générales peuvent aider : pièce fraîche, vêtements légers, réduction des déclencheurs comme alcool, épices ou stress. "
        "Si cela perturbe fortement votre vie, discutez-en avec un professionnel de santé."
    ),
    "sleep_issues": (
        "Les troubles du sommeil peuvent être liés aux sueurs nocturnes, au stress ou aux changements hormonaux. "
        "Une routine régulière, une chambre fraîche et moins d'écrans le soir peuvent aider. "
        "Consultez si l'insomnie devient persistante ou très difficile à vivre."
    ),
    "mood_changes": (
        "Les changements d'humeur, irritabilité ou anxiété peuvent arriver durant cette période. "
        "Parler à une personne de confiance, bouger régulièrement et chercher du soutien peut être utile. "
        "Si vous vous sentez en danger ou avez des idées suicidaires, contactez immédiatement les services d'urgence ou une ligne de crise."
    ),
    "cycle_changes": (
        "Les cycles peuvent devenir irréguliers pendant la périménopause. "
        "Cependant, des saignements très abondants, inhabituels ou après la ménopause doivent être évalués par un professionnel de santé."
    ),
    "bone_health": (
        "La santé osseuse devient importante après la ménopause. "
        "L'activité physique, l'apport en calcium, la vitamine D et l'évaluation du risque d'ostéoporose peuvent être discutés avec un professionnel."
    ),
    "heart_health": (
        "Le risque cardiovasculaire peut évoluer avec l'âge et la ménopause. "
        "Il est utile de surveiller tension artérielle, cholestérol, activité physique, alimentation et tabac avec un professionnel de santé."
    ),
    "lifestyle": (
        "Des habitudes de vie peuvent soutenir le bien-être : activité physique adaptée, alimentation équilibrée, sommeil régulier, réduction du stress, hydratation et soutien social."
    ),
    "medical_help": (
        "Il est préférable de consulter un professionnel de santé pour des symptômes inquiétants, persistants, douloureux, très abondants ou inhabituels. "
        "En cas de douleur thoracique, difficulté à respirer, malaise important ou danger immédiat, contactez les services d'urgence."
    ),
}

URGENT_KEYWORDS = [
    "douleur thoracique", "mal à la poitrine", "je veux mourir", "suicide",
    "idées suicidaires", "saignement abondant", "saigne beaucoup",
    "après la ménopause", "difficulté à respirer", "essoufflement",
    "douleur sévère", "malaise important"
]

def has_urgent_signal(text):
    lower = text.lower()
    return any(keyword in lower for keyword in URGENT_KEYWORDS)

def build_response(intent, confidence, text):
    if has_urgent_signal(text):
        return (
            "Votre message contient un signe qui mérite une attention rapide. "
            "Contactez un professionnel de santé ou les services d'urgence locaux si les symptômes sont sévères, soudains ou inquiétants."
        )

    response = RESPONSES.get(
        intent,
        "Je ne suis pas certain(e) d'avoir bien compris. Pour une réponse adaptée, parlez-en à un professionnel de santé."
    )

    if confidence < 0.45:
        response = "Je ne suis pas certain(e) d'avoir bien compris. " + response

    return response + " Ceci est une information générale, pas un avis médical personnalisé."
