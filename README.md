# Assistant d'information sur la ménopause 🌸🤖

Projet **AI for Good / santé des femmes** avec données imaginées, prêt pour **GitHub** et **Google Colab**.

## Objectif

Créer un assistant IA éducatif capable de classifier des questions fictives liées à la ménopause et de fournir des réponses générales, prudentes et non médicales.

Intentions détectées :

- `hot_flashes` : bouffées de chaleur ;
- `sleep_issues` : sommeil ;
- `mood_changes` : humeur et anxiété ;
- `cycle_changes` : changements menstruels ;
- `bone_health` : santé osseuse ;
- `heart_health` : santé cardiovasculaire ;
- `lifestyle` : habitudes de vie ;
- `medical_help` : quand consulter.

> ⚠️ Ce projet est pédagogique. Il ne remplace pas un médecin, une infirmière, une pharmacienne ou un professionnel de santé.

## Fonctionnalités

- Génération d'un dataset fictif de questions.
- Modèle NLP simple avec TF-IDF + Logistic Regression.
- Classification de l'intention.
- Réponses éducatives générales.
- Détection de situations où consulter.
- Notebook Google Colab inclus.
- Structure prête pour GitHub.

## Structure

```text
menopause_information_assistant_project/
├── data/
│   └── menopause_questions_fake_dataset.csv
├── notebooks/
│   └── menopause_information_assistant_colab.ipynb
├── outputs/
├── src/
│   ├── generate_fake_data.py
│   ├── train_intent_model.py
│   ├── health_responses.py
│   ├── assistant_demo.py
│   └── utils.py
├── requirements.txt
├── README.md
└── .github/workflows/python-check.yml
```

## Installation

```bash
pip install -r requirements.txt
```

## Exécution locale

```bash
python src/generate_fake_data.py
python src/train_intent_model.py
python src/assistant_demo.py
```

## Google Colab

Ouvre :

```text
notebooks/menopause_information_assistant_colab.ipynb
```

Puis exécute les cellules.

## Exemple

Question :

```text
J'ai des bouffées de chaleur la nuit, est-ce normal ?
```

Sortie :

```text
Intention : hot_flashes
Réponse : Les bouffées de chaleur sont fréquentes pendant la périménopause et la ménopause...
```

## Limites importantes

Ce projet utilise des données fictives.  
Il ne donne pas de diagnostic, de prescription ou de traitement personnalisé.

Pour un usage réel, il faudrait :

- validation médicale ;
- ressources locales fiables ;
- gestion des urgences ;
- respect de la confidentialité ;
- supervision humaine ;
- tests de sécurité.

## Signaux nécessitant une consultation

L'assistant recommande de consulter un professionnel si la personne mentionne par exemple :

- saignements abondants ou après la ménopause ;
- douleur thoracique ;
- essoufflement important ;
- idées suicidaires ;
- douleur sévère ;
- symptômes inquiétants ou inhabituels.

## Licence

MIT
