from deck import Card
from deck import Deck

# Player and Dealer classes
# -------------------------


class Player:
    def __init__(self, bankroll=500.0):
        self.hand = []
        self.bankroll = float(bankroll)
        self.current_bet = 0.0

    def draw_card(self, deck):
        card = deck.shuffle()
        self.hand.append(card)

    def get_score(self):
        total = 0
        ace_count = 0

        for card in self.hand:
            total += card.value
            if card.rank == 'A':
                ace_count += 1

        # Convert Aces from 11 to 1 if we're over 21
        while total > 21 and ace_count > 0:
            total -= 10
            ace_count -= 1

        return total

    def reset_hand(self):
        self.hand = []

    def place_bet(self, amount):
        if amount <= 0 or amount > self.bankroll:
            raise ValueError("Bet must be greater than 0 and within your bankroll.")
        self.current_bet = round(float(amount), 2)
        self.bankroll = round(self.bankroll - self.current_bet, 2)

    def can_double_down(self):
        return len(self.hand) == 2 and self.bankroll >= self.current_bet

    def double_bet(self):
        if not self.can_double_down():
            raise ValueError("Insufficient funds or too many cards to double down.")
        self.bankroll = round(self.bankroll - self.current_bet, 2)
        self.current_bet = round(self.current_bet * 2, 2)

    def win_bet(self):
        # 1:1 payout (returns original stake + equal profit)
        payout = round(self.current_bet * 2, 2)
        self.bankroll = round(self.bankroll + payout, 2)
        profit = self.current_bet
        self.current_bet = 0.0
        return profit

    def win_blackjack(self):
        # 3:2 payout (returns original stake + 1.5x profit)
        profit = round(self.current_bet * 1.5, 2)
        payout = round(self.current_bet + profit, 2)
        self.bankroll = round(self.bankroll + payout, 2)
        self.current_bet = 0.0
        return profit

    def push_bet(self):
        # Returns original stake on a tie
        self.bankroll = round(self.bankroll + self.current_bet, 2)
        self.current_bet = 0.0

    def lose_bet(self):
        lost = self.current_bet
        self.current_bet = 0.0
        return lost

    def reload_bankroll(self, amount=500.0):
        self.bankroll = round(float(amount), 2)


class Dealer:
    def __init__(self):
        self.hand = []

    def draw_card(self, deck):
        card = deck.shuffle()
        self.hand.append(card)

    def get_score(self):
        total = 0
        ace_count = 0

        for card in self.hand:
            total += card.value
            if card.rank == 'A':
                ace_count += 1

        # Convert Aces from 11 to 1 if we're over 21
        while total > 21 and ace_count > 0:
            total -= 10
            ace_count -= 1

        return total

    def reset_hand(self):
        self.hand = []