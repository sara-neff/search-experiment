from otree.api import *


class C(BaseConstants):
    NAME_IN_URL = 'Payment'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    pass


class PaymentSummary(Page):
    pass

class SonaRedirect(Page):
    @staticmethod
    def vars_for_template(player):
        sona_id = player.participant.label  # set by participant_label
        link = (
            "https://berkeley.sona-systems.com/webstudy_credit.aspx?experiment_id=1976&credit_token=d1b2704cea84402cb55b16293c962ca1&survey_code=${e://Field/id}"
        )
        return {"link": link}


page_sequence = [PaymentSummary, SonaRedirect]
