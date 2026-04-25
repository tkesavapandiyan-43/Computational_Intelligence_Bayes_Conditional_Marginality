"""
Problem: Basic Probability using a Deck of Cards
=================================================
A standard deck has 52 cards: 4 suits (Hearts, Diamonds, Clubs, Spades),
each with 13 ranks (A, 2-10, J, Q, K).

Find the probability of:
  a) Drawing a King
  b) Drawing a Heart
  c) Drawing a King OR a Heart
  d) Drawing a King AND a Heart (King of Hearts)
  e) Drawing a Face card (J, Q, K)
"""

# --- Total sample space ---
total_cards = 52

# --- Favorable outcomes ---
kings = 4           # 4 kings in the deck
hearts = 13         # 13 hearts in the deck
king_of_hearts = 1  # only 1 King of Hearts
face_cards = 12     # J, Q, K in each of 4 suits = 3 × 4

# --- Probability Calculations ---
# P(A) = Number of favorable outcomes / Total outcomes

p_king = kings / total_cards
p_heart = hearts / total_cards
p_king_and_heart = king_of_hearts / total_cards

# P(King OR Heart) = P(King) + P(Heart) - P(King AND Heart)  [Inclusion-Exclusion]
p_king_or_heart = p_king + p_heart - p_king_and_heart

p_face = face_cards / total_cards

# --- Display Results ---
print("=" * 55)
print("   PROBABILITY WITH A STANDARD DECK OF 52 CARDS")
print("=" * 55)

print(f"\nTotal cards in the deck : {total_cards}")
print("-" * 55)

print(f"\na) P(King)              = {kings}/{total_cards} = {p_king:.4f}")
print(f"b) P(Heart)             = {hearts}/{total_cards} = {p_heart:.4f}")
print(f"c) P(King AND Heart)    = {king_of_hearts}/{total_cards} = {p_king_and_heart:.4f}")
print(f"d) P(King OR Heart)     = P(King) + P(Heart) - P(King AND Heart)")
print(f"                        = {p_king:.4f} + {p_heart:.4f} - {p_king_and_heart:.4f}")
print(f"                        = {p_king_or_heart:.4f}")
print(f"e) P(Face Card)         = {face_cards}/{total_cards} = {p_face:.4f}")

print("\n" + "=" * 55)
print("   VERIFICATION USING FRACTIONS")
print("=" * 55)

from fractions import Fraction

print(f"\na) P(King)           = {Fraction(kings, total_cards)}")
print(f"b) P(Heart)          = {Fraction(hearts, total_cards)}")
print(f"c) P(King AND Heart) = {Fraction(king_of_hearts, total_cards)}")
print(f"d) P(King OR Heart)  = {Fraction(kings, total_cards) + Fraction(hearts, total_cards) - Fraction(king_of_hearts, total_cards)}")
print(f"e) P(Face Card)      = {Fraction(face_cards, total_cards)}")
