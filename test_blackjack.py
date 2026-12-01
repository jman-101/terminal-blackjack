import os
import unittest
from deck import Card, Deck
from player import Dealer, Player
from stats_manager import DEFAULT_STATS, load_stats, record_round, save_stats


class TestDeck(unittest.TestCase):
    def test_standard_52_card_deck(self):
        deck = Deck()
        self.assertEqual(len(deck.cards), 52)
        tens = [card for card in deck.cards if card.rank == 10]
        self.assertEqual(len(tens), 4)
        for card in tens:
            self.assertEqual(card.value, 10)

    def test_deck_resets_automatically_when_empty(self):
        deck = Deck()
        drawn = [deck.shuffle() for _ in range(52)]
        self.assertEqual(len(drawn), 52)
        extra_card = deck.shuffle()
        self.assertIsInstance(extra_card, Card)


class TestPlayerAndBankroll(unittest.TestCase):
    def test_ace_adjustment(self):
        player = Player()
        player.hand = [Card('A', 'Spades'), Card('A', 'Hearts'), Card(9, 'Clubs')]
        self.assertEqual(player.get_score(), 21)

    def test_standard_win_payout(self):
        player = Player(bankroll=500.0)
        player.place_bet(50)
        self.assertEqual(player.bankroll, 450.0)
        profit = player.win_bet()
        self.assertEqual(profit, 50.0)
        self.assertEqual(player.bankroll, 550.0)

    def test_natural_blackjack_payout_3_to_2(self):
        player = Player(bankroll=500.0)
        player.place_bet(50)
        profit = player.win_blackjack()
        self.assertEqual(profit, 75.0)
        self.assertEqual(player.bankroll, 575.0)

    def test_double_down_bet_doubling(self):
        player = Player(bankroll=500.0)
        player.hand = [Card(5, 'Clubs'), Card(6, 'Diamonds')]
        player.place_bet(100)
        self.assertTrue(player.can_double_down())
        player.double_bet()
        self.assertEqual(player.current_bet, 200.0)
        self.assertEqual(player.bankroll, 300.0)

    def test_invalid_bet_raises_error(self):
        player = Player(bankroll=100.0)
        with self.assertRaises(ValueError):
            player.place_bet(150)
        with self.assertRaises(ValueError):
            player.place_bet(0)


class TestStatsManager(unittest.TestCase):
    def setUp(self):
        self.test_file = "test_stats_temp.json"

    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)

    def test_save_and_load_stats(self):
        stats = DEFAULT_STATS.copy()
        record_round(stats, "win", 575.0, is_blackjack=True)
        record_round(stats, "loss", 525.0)
        save_stats(stats, self.test_file)

        loaded = load_stats(self.test_file)
        self.assertEqual(loaded["hands_played"], 2)
        self.assertEqual(loaded["wins"], 1)
        self.assertEqual(loaded["blackjacks"], 1)
        self.assertEqual(loaded["losses"], 1)
        self.assertEqual(loaded["bankroll"], 525.0)

    def test_corrupted_json_falls_back_to_defaults(self):
        with open(self.test_file, "w", encoding="utf-8") as file:
            file.write("{not valid json")
        loaded = load_stats(self.test_file)
        self.assertEqual(loaded, DEFAULT_STATS)


if __name__ == "__main__":
    unittest.main()