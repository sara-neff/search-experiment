from otree.api import *


author = 'Sara Neff'

doc = """
Comprehension check for instructions.
"""


class C(BaseConstants):
    NAME_IN_URL = 'check'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1


class Subsession(BaseSubsession):
    pass


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    # Q1: click once vs multiple times
    q1_clicks = models.StringField(
        label='1. A square can be clicked on:',
        choices=[
            ['once', 'A) only once'],
            ['multiple', 'B) multiple times'],
        ],
        widget=widgets.RadioSelect,
    )

    # Q2: sum vs highest
    q2_payment = models.StringField(
        label='2. If a task is chosen for payment, the payment depends on:',
        choices=[
            ['sum', 'A) the sum of the values of all squares clicked during that task'],
            ['max', 'B) the highest value of a square clicked during that task'],
        ],
        widget=widgets.RadioSelect,
    )


class Check(Page):
    form_model = 'player'
    form_fields = ['q1_clicks', 'q2_payment']

    @staticmethod
    def error_message(player: Player, values):
        # If you want to FORCE correct answers before proceeding, uncomment below
        # correct_q1 = 'once'
        # correct_q2 = 'sum'
        # errors = {}
        # if values['q1_clicks'] != correct_q1:
        #     errors['q1_clicks'] = 'Incorrect. In this task, a square can be clicked only once.'
        # if values['q2_payment'] != correct_q2:
        #     errors['q2_payment'] = 'Incorrect. Payment depends on the sum of clicked values.'
        # return errors if errors else None
        return None


page_sequence = [Check]


def custom_export(players):
    yield [
        'participant_code',
        'session_code',
        'q1_clicks',
        'q2_payment',
    ]
    for p in players:
        yield [
            p.participant.code,
            p.session.code,
            p.q1_clicks,
            p.q2_payment,
        ]
