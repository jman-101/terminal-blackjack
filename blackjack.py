import time
from deck import Deck
from player import Dealer
from player import Player
from stats_manager import (
    format_stats_summary,
    load_stats,
    record_round,
    save_stats,
)


def show_hand(name, hand):
    print(f"\n{name}'s hand:")
    for card in hand:
        print(card)


def get_valid_input(prompt, valid_options):
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_options:
            return choice
        options_text = "', '".join(valid_options)
        print(f"Invalid input. Please enter '{options_text}'.")


def get_valid_bet(bankroll):
    while True:
        raw = input(f"Enter your bet (Available bankroll: ${bankroll:.2f}): $").strip()
        try:
            bet = round(float(raw), 2)
            if bet <= 0:
                print("Bet must be greater than $0.")
            elif bet > bankroll:
                print(f"Insufficient funds. Maximum bet is ${bankroll:.2f}.")
            else:
                return bet
        except ValueError:
            print("Invalid amount. Please enter a valid number (e.g., 25 or 50).")


def main():
    # -----
    # Setup
    # -----
    stats = load_stats()
    dealer = Dealer()
    player = Player(bankroll=stats["bankroll"])
    deck = Deck()

    print("Welcome to Terminal Blackjack!")
    if stats["hands_played"] > 0:
        print(
            f"Loaded saved session: {stats['hands_played']} hands played | "
            f"Bankroll: ${player.bankroll:.2f}"
        )
    else:
        print(f"Starting Bankroll: ${player.bankroll:.2f}")

    get_valid_input("Type 'play' to begin a new game: ", ["play"])

    # ---------
    # Game Loop
    # ---------
    while True:
        print("\n" + "-" * 40)

        if player.bankroll <= 0:
            print("You are out of chips!")
            reload_choice = get_valid_input(
                "Reload $500.00 to keep playing? (yes/no): ", ["yes", "no"]
            )
            if reload_choice == "yes":
                player.reload_bankroll(500.0)
                stats["bankroll"] = player.bankroll
                save_stats(stats)
                print(f"Bankroll reloaded to ${player.bankroll:.2f}.")
            else:
                break

        bet_amount = get_valid_bet(player.bankroll)
        player.place_bet(bet_amount)
        print(
            f"Bet placed: ${player.current_bet:.2f} | "
            f"Remaining Bankroll: ${player.bankroll:.2f}"
        )

        dealer_score = 0
        player_score = 0
        player_bust = False
        round_over = False
        outcome = None
        is_blackjack = False

        dealer.reset_hand()
        player.reset_hand()
        deck.reset_deck()

        # Dealer draws 2 cards
        dealer.draw_card(deck)
        dealer.draw_card(deck)

        time.sleep(1)

        # Reveal 1 dealer card
        print("\nDealer's Hand:")
        print(dealer.hand[0])
        print("Second card is face down")

        time.sleep(1)

        # Player draws 2 cards
        player.draw_card(deck)
        player.draw_card(deck)

        show_hand("Player", player.hand)

        player_score = player.get_score()
        print("Player score:", player_score)

        time.sleep(1)

        # Check for natural Blackjack on initial 2 cards
        dealer_score = dealer.get_score()
        if player_score == 21 and dealer_score == 21:
            print("\nYou and the dealer both have Blackjack! It's a push.")
            show_hand("Dealer", dealer.hand)
            player.push_bet()
            outcome = "push"
            round_over = True
        elif dealer_score == 21:
            print("\nDealer has Blackjack! You lose.")
            show_hand("Dealer", dealer.hand)
            lost = player.lose_bet()
            print(f"You lost ${lost:.2f}.")
            outcome = "loss"
            round_over = True
        elif player_score == 21:
            print("\nNatural Blackjack! You win 3:2!")
            show_hand("Dealer", dealer.hand)
            profit = player.win_blackjack()
            print(f"You won ${profit:.2f}!")
            outcome = "win"
            is_blackjack = True
            round_over = True

        # -----------
        # Player Turn
        # -----------
        if not round_over:
            while True:
                if player_score == 21:
                    print("You reached 21! Standing automatically.")
                    break

                if player.can_double_down():
                    player_turn = get_valid_input(
                        "Enter 'hit', 'stand', or 'double': ",
                        ["hit", "stand", "double"]
                    )
                else:
                    player_turn = get_valid_input(
                        "Enter 'hit' or 'stand': ",
                        ["hit", "stand"]
                    )

                if player_turn == "hit":
                    player.draw_card(deck)
                    show_hand("Player", player.hand)
                    player_score = player.get_score()
                    print("Player score:", player_score)

                    if player_score > 21:
                        print("You bust!")
                        player_bust = True
                        break

                elif player_turn == "double":
                    player.double_bet()
                    print(
                        f"Doubled down! Total bet: ${player.current_bet:.2f} | "
                        f"Remaining Bankroll: ${player.bankroll:.2f}"
                    )
                    player.draw_card(deck)
                    show_hand("Player", player.hand)
                    player_score = player.get_score()
                    print("Player score:", player_score)

                    if player_score > 21:
                        print("You bust!")
                        player_bust = True
                    break

                elif player_turn == "stand":
                    break

            time.sleep(1)

            if player_bust:
                show_hand("Dealer", dealer.hand)
                lost = player.lose_bet()
                print(f"Dealer wins! You lost ${lost:.2f}.")
                outcome = "loss"
                round_over = True

            # ------------
            # Dealer Logic
            # ------------
            if not round_over:
                show_hand("Dealer", dealer.hand)

                while dealer_score < 17:
                    dealer.draw_card(deck)
                    print("Dealer draws:", dealer.hand[-1])
                    dealer_score = dealer.get_score()

                if dealer_score > 21:
                    print("Dealer busts!")
                    profit = player.win_bet()
                    print(f"You win ${profit:.2f}!")
                    outcome = "win"
                elif player_score > dealer_score:
                    profit = player.win_bet()
                    print(f"You win ${profit:.2f}!")
                    outcome = "win"
                elif dealer_score > player_score:
                    lost = player.lose_bet()
                    print(f"Dealer wins! You lost ${lost:.2f}.")
                    outcome = "loss"
                else:
                    player.push_bet()
                    print("It's a push! Your bet has been returned.")
                    outcome = "push"

        # Save stats after each round
        record_round(stats, outcome, player.bankroll, is_blackjack=is_blackjack)
        save_stats(stats)

        # Final Score & Bankroll
        print(f"\nFinal Scores - You: {player_score} | Dealer: {dealer_score}")
        print(f"Current Bankroll: ${player.bankroll:.2f}")

        play_again = get_valid_input("Play again? (yes/no): ", ["yes", "no"])
        if play_again == "no":
            break

    # Save final state and show career summary
    save_stats(stats)
    print(format_stats_summary(stats))
    print("Progress saved to stats.json. Thanks for playing!")


if __name__ == "__main__":
    main()