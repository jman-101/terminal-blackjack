import time
from deck import Deck
from player import Dealer
from player import Player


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


# -----
# Setup
# -----
dealer = Dealer()
player = Player()
deck = Deck()

get_valid_input("Type 'play' to begin a new game: ", ["play"])

# ---------
# Game Loop
# ---------
while True:
    print("\n" + "-" * 40)
    dealer_score = 0
    player_score = 0
    player_bust = False
    round_over = False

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
        print("\nYou and the dealer both have Blackjack! It's a tie!")
        show_hand("Dealer", dealer.hand)
        round_over = True
    elif dealer_score == 21:
        print("\nDealer has Blackjack! You lose.")
        show_hand("Dealer", dealer.hand)
        round_over = True
    elif player_score == 21:
        print("\nBlackjack! You win!")
        show_hand("Dealer", dealer.hand)
        round_over = True

    # -----------
    # Player Turn
    # -----------
    if not round_over:
        while True:
            # Auto-stand if player hits to 21
            if player_score == 21:
                print("You reached 21! Standing automatically.")
                break

            # Allow Double Down only on the initial two cards
            if len(player.hand) == 2:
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
                print("You chose to Double Down! Drawing one final card...")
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
            print("Dealer wins!")
            round_over = True

        # ------------
        # Dealer Logic
        # ------------
        if not round_over:
            show_hand("Dealer", dealer.hand)

            # Dealer draws more if total < 17
            while dealer_score < 17:
                dealer.draw_card(deck)
                print("Dealer draws:", dealer.hand[-1])
                dealer_score = dealer.get_score()

            if dealer_score > 21:
                print("Dealer busts!")
                print("You win!")
            elif player_score > dealer_score:
                print("You win!")
            elif dealer_score > player_score:
                print("Dealer wins!")
            else:
                print("It's a tie!")

    # Final Score
    print(f"\nFinal Scores - You: {player_score} | Dealer: {dealer_score}")

    play_again = get_valid_input("Play again? (yes/no): ", ["yes", "no"])
    if play_again == "no":
        break