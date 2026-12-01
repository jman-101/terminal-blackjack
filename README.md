# Terminal Blackjack (Improved Fork)

## Original Project
This project is a forked and improved version of [Harkin-13/terminal-blackjack](https://github.com/Harkin-13/terminal-blackjack) by Seán Harkin, licensed under the MIT License.

## Original Functionality
The upstream repository provided a command-line, object-oriented Blackjack game written in Python across three modules (deck.py, player.py, and blackjack.py). It supported single-player rounds against an automated dealer (hit on 16 or less, stand on 17 or higher), Ace value adjustment (11 to 1), and a replay loop.

During initial exploration, several issues and limitations were identified:
- deck.py omitted the "10" rank from rank_list, creating a 48-card deck instead of a standard 52-card deck.
- README.md referenced "python main.py", whereas the actual entry point is blackjack.py.
- Invalid user inputs during gameplay loops gave no error feedback.
- There were no wagering mechanics, bankroll tracking, Double Down option, or persistent session statistics.

## Summary of Improvements
Each improvement was developed on a dedicated Git feature branch and merged via Pull Request:

1. **52-Card Deck Fix, Input Validation, and Double Down (feature/deck-validation-double-down)**
   - Added "10" to rank_list in deck.py to restore a full 52-card deck and added automatic deck reset protection in shuffle().
   - Added get_valid_input() in blackjack.py so typos on start, action, and replay prompts display clear guidance instead of looping silently.
   - Separated natural 21 detection (initial two cards) from hitting to 21 so the dealer still plays when a player hits to 21.
   - Added the 'double' (Double Down) action on the player's initial two cards, drawing one final card and standing automatically.

2. **Bankroll and Wager Management System (feature/bankroll-system)**
   - Extended the Player class in player.py with a $500.00 starting bankroll, validated betting (place_bet), Double Down affordability checks (can_double_down / double_bet), 3:2 natural Blackjack payouts (win_blackjack), 1:1 win payouts (win_bet), push refunds (push_bet), and reload support if chips hit $0.00.
   - Integrated wager prompts and live balance updates throughout blackjack.py.

3. **Persistent Session Statistics & Automated Testing (feature/session-stats)**
   - Added stats_manager.py to persist hands played, wins, natural blackjacks, losses, pushes, and bankroll in a local stats.json file with safe recovery if the file is missing or corrupted.
   - Updated blackjack.py to load saved progress on startup, save after each hand, and print a career summary upon exit.
   - Added .gitignore to keep local stats.json and __pycache__/ out of version control.
   - Added test_blackjack.py using Python's built-in unittest framework to verify deck integrity, Ace scoring, bankroll payouts, and JSON persistence.

## Installation and Run Instructions
Requires **Python 3.10 or newer** (no external packages required).

    git clone https://github.com/jman-101/terminal-blackjack.git
    cd terminal-blackjack
    python blackjack.py

*(Note: On Windows systems where the "python" alias is disabled, run "py blackjack.py" instead.)*

### Running Automated Tests

    python -m unittest test_blackjack.py -v

*(Or "py -m unittest test_blackjack.py -v" on Windows.)*

## Testing Performed and Known Limitations
- **Automated Tests:** Ran "py -m unittest test_blackjack.py -v" (9 unit tests covering the 52-card deck, deck exhaustion reset, multi-Ace scoring, 1:1 and 3:2 payouts, Double Down wagering, invalid bet exceptions, JSON save/load, and corrupted JSON fallback). All tests pass.
- **Manual Gameplay Testing:** Verified invalid inputs (negative bets, bets above bankroll, invalid action text), natural Blackjack 3:2 payouts, Double Down on two cards, bankroll reload at $0.00, and resuming a saved bankroll after closing and restarting the terminal.
- **Known Limitations:**
  - Advanced casino rules such as splitting pairs, insurance, and surrender are not implemented.
  - The deck resets after every round rather than dealing from a multi-deck casino shoe.
  - Statistics are stored locally for a single player in stats.json.

## Generative AI and Copilot Use
Generative AI (Gemini / GitHub Copilot) was used as a development collaborator to review the upstream codebase for bugs (including identifying the missing "10" rank in deck.py), structure the bankroll payout math and JSON error handling, draft unit tests, and organize the Git branching and pull request workflow. All generated code was reviewed, executed locally, tested manually and via unittest, and verified before merging into main.