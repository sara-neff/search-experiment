from otree.api import *

import random


doc = """
Your app description
"""


class C(BaseConstants):
    NAME_IN_URL = 'mpl'
    PLAYERS_PER_GROUP = None
    NUM_ROUNDS = 1
    DECISIONS = 19
    INSTRUCTIONS_TEMPLATE = __name__ + '/instructions.html'


def read_csv():
    import csv

    f = open(__name__ + '/stimuli.csv', encoding='utf-8-sig')
    rows = list(csv.DictReader(f))

    return rows


class Subsession(BaseSubsession):
    pass


def creating_session(subsession: Subsession):
    for p in subsession.get_players():
        stimuli = read_csv()
        for stim in stimuli:
            Trial.create(player=p, **stim)


class Group(BaseGroup):
    pass


class Player(BasePlayer):
    chose_lottery = models.BooleanField(initial=False)
    won_lottery = models.BooleanField(initial=False)
    for j in range(1, C.DECISIONS+1):
        locals()['mpl_' + str(j)] = models.BooleanField()


class Trial(ExtraModel):
    player = models.Link(Player)
    sure_payoff = models.CurrencyField()
    lottery_high = models.CurrencyField()
    lottery_low = models.CurrencyField()
    probability_percent = models.IntegerField()
    chose_lottery = models.BooleanField()
    is_selected = models.BooleanField(initial=False)


# PAGES
class Play(Page):
    @staticmethod
    def vars_for_template(player: Player):
        return dict(trials=Trial.filter(player=player))

    @staticmethod
    def live_method(player: Player, data):
        [trial] = Trial.filter(player=player, id=data['trial_id'])
        trial.chose_lottery = data['chose_lottery']

    @staticmethod
    def before_next_page(player: Player, timeout_happened):
        choices = []
        for amount in range(50, 525, 25):
            [trial] = Trial.filter(player=player, sure_payoff=amount)
            choices.append(trial.chose_lottery)
        player.mpl_1 = choices[0]
        player.mpl_2 = choices[1]
        player.mpl_3 = choices[2]
        player.mpl_4 = choices[3]
        player.mpl_5 = choices[4]
        player.mpl_6 = choices[5]
        player.mpl_7 = choices[6]
        player.mpl_8 = choices[7]
        player.mpl_9 = choices[8]
        player.mpl_10 = choices[9]
        player.mpl_11 = choices[10]
        player.mpl_12 = choices[11]
        player.mpl_13 = choices[12]
        player.mpl_14 = choices[13]
        player.mpl_15 = choices[14]
        player.mpl_16 = choices[15]
        player.mpl_17 = choices[16]
        player.mpl_18 = choices[17]
        player.mpl_19 = choices[18]
        pp = player.participant
        trials = Trial.filter(player=player)
        selected_trial = random.choice(trials)
        pp.random_round_part2 = int(selected_trial.sure_payoff / 25 - 1)
        pp.lottery_percent = selected_trial.probability_percent
        selected_trial.is_selected = True
        player.chose_lottery = selected_trial.chose_lottery
        pp.chose_lottery = player.field_maybe_none('chose_lottery')
        if player.field_maybe_none('chose_lottery'):
            player.won_lottery = selected_trial.probability_percent > 50
            pp.won_lottery = player.won_lottery
            if player.won_lottery:
                payoff = selected_trial.lottery_high
            else:
                payoff = selected_trial.lottery_low
        else:
            payoff = selected_trial.sure_payoff
        player.payoff = payoff
        pp.payoff_part2 = player.payoff


class InstructionsPage(Page):
    pass


page_sequence = [InstructionsPage, Play]


def custom_export(players):
    yield [
        'participant',
        'mpl_1',
        'mpl_2',
        'mpl_3',
        'mpl_4',
        'mpl_5',
        'mpl_6',
        'mpl_7',
        'mpl_8',
        'mpl_9',
        'mpl_10',
        'mpl_11',
        'mpl_12',
        'mpl_13',
        'mpl_14',
        'mpl_15',
        'mpl_16',
        'mpl_17',
        'mpl_18',
        'mpl_19'
    ]
    for p in players:
        pp = p.participant
        yield [
            pp.code,
            p.mpl_1,
            p.mpl_2,
            p.mpl_3,
            p.mpl_4,
            p.mpl_5,
            p.mpl_6,
            p.mpl_7,
            p.mpl_8,
            p.mpl_9,
            p.mpl_10,
            p.mpl_11,
            p.mpl_12,
            p.mpl_13,
            p.mpl_14,
            p.mpl_15,
            p.mpl_16,
            p.mpl_17,
            p.mpl_18,
            p.mpl_19
        ]