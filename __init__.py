from otree.api import *


doc = """
Étudier les comportements et attitudes écologiques des participants
"""


class C(BaseConstants):
    NAME_IN_URL = 'Enquête_en_ligne'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1

    # Créer dictionnaire ACTIONS pour permettre le choix multiple
    ACTIONS = [
        dict(name='reduire_energie',
             label="Réduire ma consommation d'énergie à la maison (ex. chauffage, électricité)"),
        dict(name='transport_eco',
             label="Adopter ou augmenter l'usage de transports écologiques (ex. vélo, transports en commun)"),
        dict(name='reduire_plastique',
             label="Réduire ma consommation de plastique"),
        dict(name='action_collective',
             label="Participer à des actions collectives pour l'environnement (ex. nettoyage de quartier, manifestations)"),
        dict(name='aucune',
             label="Aucune de ces actions"),
    ]


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    methode_transport = models.StringField(
        label='Quelle est votre principale méthode de transport pour les déplacements quotidiens ?',
        choices=['Voiture personnelle', 'Transports en commun', 'Vélo ou marche', 'Autre'],
        widget=widgets.RadioSelect
    )
    voiture_frq_utilisation = models.StringField(
        label='Combien de fois par semaine utilisez-vous votre voiture pour des déplacements de moins de 5 km ?',
        choices=['Jamais',
                 '1 à 2 fois par semaine',
                 '3 à 4 fois par semaine',
                 '5 fois ou plus par semaine'],
        widget=widgets.RadioSelect
    )
    voiture_interet_eco = models.StringField(
        label="Envisagez-vous d'adopter des modes de transport plus écologiques à l'avenir?",
        choices=['Oui, pour des raisons environnementales',
                 'Oui, pour réduire mes dépenses',
                 "Non, par manque d'alternatives adéquates",
                 "Non, je préfère utiliser ma voiture"],
        widget=widgets.RadioSelect
    )
    facteur_influencant = models.StringField(
        label="Quels sont les principaux facteurs qui influencent votre choix de ce mode de transport ?",
        choices=["Soucis environnemental",
                 "Coût économique",
                 "Praticité",
                 "Santé ou forme physique",
                 "Autres raisons"],
        widget=widgets.RadioSelect
    )

    difficulte = models.StringField(
        label="Rencontrez-vous des difficultés pour maintenir ce choix de transport écologique ?",
        choices=["Non, aucun problème",
                 "Oui, manque d'infrastructures (ex. pistes cyclables, horaires de bus)",
                 "Oui, manque de sécurité",
                 "Oui, conditions météorologiques"],
        widget=widgets.RadioSelect
    )
    attitude = models.StringField(
        label="Dans quelle mesure êtes-vous d'accord avec l'affirmation : 'Les actions individuelles peuvent avoir un impact significatif sur l'environnement' ?",
        choices=["Tout à fait d'accord",
                 "Plutôt d'accord",
                 "Ni d'accord ni en désaccord",
                 "Plutôt pas d'accord",
                 "Pas du tout d'accord"],
        widget=widgets.RadioSelect
    )
    # form field pour un choix unique de réponse au question concernant action de participant
    """
    action = models.StringField(
        label="Quelles actions concrètes êtes-vous prêt(e) à prendre pour réduire votre empreinte écologique ?",
        choices=["Réduire ma consommation d'énergie à la maison (ex. chauffage, électricité)",
                 "Adopter ou augmenter l'usage de transports écologiques (ex. vélo, transports en commun)",
                 "Réduire ma consommation de plastique",
                 "Participer à des actions collectives pour l'environnement (ex. nettoyage de quartier, manifestations)",
                 "Aucune de ces actions"],
        widget=widgets.RadioSelect
    )
    """
    # Utiliser les constances de ACTIONS pour permettre le choix multiple
    reduire_energie = models.BooleanField(blank=True)
    transport_eco = models.BooleanField(blank=True)
    reduire_plastique = models.BooleanField(blank=True)
    action_collective = models.BooleanField(blank=True)
    aucune = models.BooleanField(blank=True)


# PAGES
class QuestionsGenerales(Page):
    form_model = "player"
    form_fields = ["methode_transport"]


class QuestionsSpecifiques1(Page):
    form_model = "player"
    form_fields = ["voiture_frq_utilisation", "voiture_interet_eco"]

    @staticmethod
    def is_displayed(player):
        return player.methode_transport == 'Voiture personnelle'


class QuestionsSpecifiques2(Page):
    form_model = "player"
    form_fields = ["facteur_influencant", "difficulte"]

    @staticmethod
    def is_displayed(player):
        return player.methode_transport != 'Voiture personnelle'


class Attitudes(Page):
    form_model = "player"
    form_fields = ["attitude"]


page_sequence = [QuestionsGenerales, QuestionsSpecifiques1, QuestionsSpecifiques2, Attitudes]
