import sys
sys.path.insert(0, "/tmp/ace/c14")
from p14 import *
from p14 import _QB

RANKS = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
SUITS = [("♠", "spades", INK), ("♣", "clubs", INK), ("♥", "hearts", CORAL), ("♦", "diamonds", CORAL)]


def pcard(rank, suit, color, w=0.62, h=0.86, size=20):
    b = RoundedRectangle(corner_radius=0.07, width=w, height=h, stroke_color=MUTED, stroke_width=1.5,
                         fill_color="#F8FAFC", fill_opacity=1)
    col = "#DC2626" if color == CORAL else "#0F172A"
    r = tx(rank, size, col, BOLD).move_to(b.get_center() + UP * h * 0.2)
    s = tx(suit, int(size * 1.1), col, BOLD).move_to(b.get_center() + DOWN * h * 0.2)
    return VGroup(b, r, s)


def deck(w=0.62, h=0.86, size=20):
    rows = VGroup()
    for sym, _, c in SUITS:
        rows.add(VGroup(*[pcard(r, sym, c, w, h, size) for r in RANKS]).arrange(RIGHT, buff=0.08))
    rows.arrange(DOWN, buff=0.12)
    return rows


def numcards(a, b, w=0.55, h=0.7, size=22, cols=None):
    g = VGroup()
    for n in range(a, b + 1):
        r = RoundedRectangle(corner_radius=0.08, width=w, height=h, stroke_color=SKY, stroke_width=2, fill_color=PANEL2, fill_opacity=1)
        g.add(VGroup(r, tx(str(n), size, INK, BOLD).move_to(r)))
    if cols:
        g.arrange_in_grid(cols=cols, buff=0.1)
    else:
        g.arrange(RIGHT, buff=0.1)
    return g


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 14  ·  VIDEO 3", "Count it right:", "Balls, Cards and Number Cards",
                  "Welcome back to ACE. Most probability questions in the board exam are about three things: a bag of balls, a deck of cards, or a box of numbered cards. Today we master all three.",
                  ["A deck of 52 cards: what's in it", "Textbook Example 4 and Exercise Q14, Q15", "Bags of balls and marbles",
                   "Number cards: primes, squares, multiples", "“Or” events and the shirts problem", "Practice with answers"],
                  [("First, the deck of cards, because you can't count what you don't know.", 2),
                   ("Then bags of balls, including a three-mark board question.", 1),
                   ("Then numbered cards, the board's newest favourite, and events joined by 'or'.", 2),
                   ("And practice at the end.", 1)])


# =================================================================== P1 deck
class P1(AceScene):
    part = (1, "A deck of 52 cards")

    def construct(self):
        self.backdrop()
        self.open_part()
        d = deck().move_to([0.4, 0.15, 0])
        labs = VGroup(*[tx(n, 22, c if c == CORAL else MUTED, SEMIBOLD) for _, n, c in SUITS])
        for l, row in zip(labs, d):
            l.next_to(row, LEFT, buff=0.25)
        with self.say("A deck has fifty-two cards. Four suits: spades, clubs, hearts and diamonds. Thirteen cards in each suit."):
            for row, l in zip(d, labs):
                self.play(LaggedStart(*[FadeIn(c, shift=DOWN * 0.1) for c in row], lag_ratio=0.03), FadeIn(l), run_time=0.7)
        facts = VGroup(chip("4 suits × 13 = 52", TEAL, 22), chip("26 red  ·  26 black", CORAL, 22),
                       chip("4 aces", AMBER, 22), chip("12 face cards (J, Q, K)", LAV, 22)).arrange(RIGHT, buff=0.25).move_to([0, -2.35, 0])
        if facts.width > 12.6:
            facts.scale_to_fit_width(12.6)
        with self.say("Hearts and diamonds are red: twenty-six red cards. Spades and clubs are black: twenty-six black cards."):
            self.play(FadeIn(facts[0]), FadeIn(facts[1]), run_time=0.5)
            self.play(*[d[i].animate.shift(RIGHT * 0.15) for i in (2, 3)], run_time=0.4)
            self.play(*[d[i].animate.shift(LEFT * 0.15) for i in (2, 3)], run_time=0.3)
        aces = VGroup(*[row[0] for row in d])
        abox = SurroundingRectangle(aces, color=AMBER, buff=0.06, stroke_width=4)
        with self.say("Each suit has one ace, so there are four aces."):
            self.play(Create(abox), FadeIn(facts[2]), run_time=0.6)
        faces = VGroup(*[VGroup(*row[10:13]) for row in d])
        fbox = SurroundingRectangle(faces, color=LAV, buff=0.06, stroke_width=4)
        with self.say("And the jack, queen and king are the face cards. Three per suit, times four suits: twelve face cards. Remember, the ace is NOT a face card."):
            self.play(Create(fbox), FadeIn(facts[3]), run_time=0.6)
            self.sfx("chime", -14)
        self.wait(1)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 4", ["One card is drawn from a well-shuffled deck of 52 cards. Calculate the probability that the card will (i) be an ace, (ii) not be an ace."], AMBER, y=2.45, size=28)
        show_q(self, g, "Example four. One card is drawn from a well-shuffled deck of fifty-two cards. Find the probability that it is an ace, and that it is not an ace.", think=4)
        lines = ["Well-shuffled  →  52 equally likely outcomes", "(i)  aces = 4:   P(ace) = 4/52 = 1/13", "(ii)  not ace = 52 − 4 = 48:   P = 48/52 = 12/13", "Check:  1 − 1/13 = 12/13"]
        narr = ["Well-shuffled means all fifty-two cards are equally likely.", "There are four aces. Four by fifty-two, one by thirteen.",
                "Cards that are not aces: fifty-two minus four, forty-eight. Forty-eight by fifty-two, twelve by thirteen.",
                "Or use the complement: one minus one thirteenth, twelve thirteenths. Same answer."]
        solve_block(self, lines, narr, x=-5.6, y=0.95, size=31)
        self.close_part()


# =================================================================== P2 Q14 Q15
class P2(AceScene):
    part = (2, "Exercise 14.1 Q14 and Q15")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Exercise 14.1  ·  Q14", ["One card is drawn from a well-shuffled deck of 52 cards. Find the probability of getting (i) a king of red colour (ii) a face card (iii) a red face card (iv) the jack of hearts (v) a spade (vi) the queen of diamonds."], SKY, y=2.45, size=26)
        show_q(self, g, "Exercise fourteen point one, question fourteen. Six parts. We'll do the first three together, and the other three are your practice at the end.", think=3)
        d = deck(0.32, 0.45, 11).move_to([4.05, -1.2, 0])
        self.play(FadeIn(d), run_time=0.6)
        reds_k = VGroup(d[2][12], d[3][12])
        lines = ["(i)  red kings: K♥, K♦ = 2   →   2/52 = 1/26", "(ii)  face cards = 12   →   12/52 = 3/13", "(iii)  red face cards = 3 × 2 = 6   →   6/52 = 3/26"]
        narr = ["Red kings: the king of hearts and the king of diamonds. Two. Two by fifty-two is one by twenty-six.",
                "Face cards: twelve. Twelve by fifty-two, three by thirteen.",
                "Red face cards: jack, queen, king of hearts, and of diamonds. Six. Six by fifty-two, three by twenty-six."]
        sb = steps_col(lines, x=-6.3, y=min(0.6, _QB[0] - 0.3), size=23, hl={0, 1, 2})
        _QB[0] = 9.0
        hl = [reds_k, VGroup(*[c for row in d for c in row[10:13]]), VGroup(*[c for row in d[2:] for c in row[10:13]])]
        prev = None
        for l, n, h in zip(sb, narr, hl):
            with self.say(n):
                self.play(FadeIn(l, shift=UP * 0.15), run_time=0.5)
                anims = [c[0].animate.set_fill(AMBER, 1) for c in h]
                if prev is not None:
                    anims += [c[0].animate.set_fill("#F8FAFC", 1) for c in prev]
                self.play(*anims, run_time=0.5)
            prev = h
        self.clear_content(0.5)

        g = q_card("Textbook  Exercise 14.1  ·  Q15", ["Five cards, the ten, jack, queen, king and ace of diamonds, are well-shuffled with their face downwards. One card is then picked up at random. (i) What is the probability that the card is the queen? (ii) If the queen is drawn and put aside, what is the probability that the second card picked up is (a) an ace? (b) a queen?"], LAV, y=2.45, size=25)
        show_q(self, g, "Question fifteen. Five diamond cards: ten, jack, queen, king and ace, face down. One is picked. What is the probability it's the queen? Then, the queen is put aside. What's the probability that the next card is an ace? And a queen?", think=5)
        five = VGroup(*[pcard(r, "♦", CORAL, 0.8, 1.1, 24) for r in ["10", "J", "Q", "K", "A"]]).arrange(RIGHT, buff=0.2).move_to([3.4, -1.1, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in five], lag_ratio=0.1), run_time=0.7)
        with self.say("Five cards, one queen. So the probability of the queen is one fifth."):
            l1 = steps_col(["(i)  P(queen) = 1/5"], x=-6.2, y=-0.7, size=30, hl={0})
            self.play(FadeIn(l1), run_time=0.5)
        with self.say("Now the queen is put aside. Only four cards are left."):
            self.play(five[2].animate.shift(DOWN * 1.3).set_opacity(0.3), run_time=0.6)
        with self.say("One ace among four cards: one quarter."):
            l2 = steps_col(["(ii)(a)  P(ace) = 1/4"], x=-6.2, y=-1.35, size=30, hl={0})
            self.play(FadeIn(l2), run_time=0.5)
        with self.say("And a queen? There is no queen left. That's an impossible event, so the probability is zero."):
            l3 = steps_col(["(ii)(b)  P(queen) = 0/4 = 0"], x=-6.2, y=-2.0, size=30, hl={0})
            self.play(FadeIn(l3), run_time=0.5)
            self.sfx("correct", -12)
        self.close_part()


# =================================================================== P3 balls
class P3(AceScene):
    part = (3, "Bags of balls and marbles")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 8", ["A box contains 3 blue, 2 white, and 4 red marbles. If a marble is drawn at random from the box, what is the probability that it will be (i) white? (ii) blue? (iii) red?"], AMBER, y=2.45, size=27)
        show_q(self, g, "Example eight. A box has three blue, two white and four red marbles. One is drawn at random. Find the probability of white, blue, and red.", think=4)
        cols = [SKY] * 3 + [INK] * 2 + [CORAL] * 4
        bag = VGroup(*[ball(c, 0.26) for c in cols]).arrange_in_grid(3, 3, buff=0.18).move_to([3.8, -0.4, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in bag], lag_ratio=0.06), run_time=0.8)
        lines = ["All possible outcomes = 3 + 2 + 4 = 9", "(i)  P(W) = 2/9", "(ii)  P(B) = 3/9 = 1/3", "(iii)  P(R) = 4/9", "Check:  2/9 + 3/9 + 4/9 = 1"]
        narr = ["First the total: three plus two plus four, nine marbles.", "White: two of nine.", "Blue: three of nine, one third.", "Red: four of nine.",
                "And the three probabilities add up to one, because these three events cover everything."]
        solve_block(self, lines, narr, x=-6.0, y=0.95, size=30)
        self.clear_content(0.5)

        g = q_card("SSLC 2020  ·  Q30  ·  3 marks", ["A bag contains 3 red balls, 5 white balls and 8 blue balls. One ball is taken out of the bag at random. Find the probability that the ball taken out is (a) a red ball, (b) not a white ball."], CORAL, y=2.45, size=27)
        show_q(self, g, "Now the board version. Twenty twenty, question thirty, three marks. A bag has three red, five white and eight blue balls. One ball is taken at random. Find the probability that it is red, and that it is not white.", think=6)
        cols = [CORAL] * 3 + [INK] * 5 + [SKY] * 8
        bag = VGroup(*[ball(c, 0.24) for c in cols]).arrange_in_grid(4, 4, buff=0.16).move_to([3.9, -0.5, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in bag], lag_ratio=0.04), run_time=0.8)
        lines = ["Total = 3 + 5 + 8 = 16", "(a)  P(red) = 3/16", "(b)  P(white) = 5/16", "P(not white) = 1 − 5/16 = 11/16"]
        narr = ["Total balls: three plus five plus eight, sixteen.", "Red: three of sixteen. Three sixteenths.", "For part b, find white first: five sixteenths.",
                "Not white is the complement: one minus five sixteenths, eleven sixteenths. You can also count: three red plus eight blue is eleven."]
        solve_block(self, lines, narr, x=-6.0, y=0.85, size=31)
        self.play(FadeIn(self.note("Typical step marking: total 1 mark, each part 1 mark. The official key may differ.", MUTED, y=-2.55, size=20)), run_time=0.4)
        self.wait(1.5)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 7", ["There are 40 students in Class X of whom 25 are girls and 15 are boys. The teacher writes each name on an identical card, stirs the cards in a bag and draws one. What is the probability that the name is of (i) a girl? (ii) a boy?"], TEAL, y=2.45, size=27)
        show_q(self, g, "Example seven. Forty students, twenty-five girls and fifteen boys. One name card is drawn from a bag. Probability of a girl? A boy?", think=4)
        lines = ["All possible outcomes = 40", "(i)  P(girl) = 25/40 = 5/8", "(ii)  P(boy) = 15/40 = 3/8   or   1 − 5/8"]
        narr = ["Forty cards, forty possible outcomes.", "Twenty-five girls: twenty-five by forty, five eighths.", "Fifteen boys: fifteen by forty, three eighths. Or one minus five eighths."]
        solve_block(self, lines, narr, x=-5.4, y=0.8, size=31)
        self.close_part()


# =================================================================== P4 number cards
class P4(AceScene):
    part = (4, "Number cards")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2023  ·  Q22  ·  2 marks", ["A box contains cards which are numbered from 9 to 19. If one card is drawn at random from the box, find the probability that it bears a prime number."], AMBER, y=2.45, size=28)
        show_q(self, g, "Twenty twenty-three, question twenty-two. Cards numbered nine to nineteen. One is drawn at random. Find the probability that it shows a prime number.", think=5)
        nc = numcards(9, 19, 0.75, 0.9, 28).move_to([0, 0.3, 0])
        with self.say("First, how many cards? Not nineteen minus nine. Count them: from nine to nineteen there are nineteen minus nine plus one, eleven cards."):
            self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in nc], lag_ratio=0.06), run_time=1.0)
            t = tx("19 − 9 + 1 = 11 cards", 30, SKY, BOLD).move_to([0, -0.7, 0])
            self.play(FadeIn(t), run_time=0.4)
        primes = [11, 13, 17, 19]
        with self.say("Now the primes: eleven, thirteen, seventeen, nineteen. Four of them. Nine and fifteen are not prime: nine is three times three, fifteen is three times five."):
            self.play(*[nc[p - 9][0].animate.set_fill(GREEN, 0.8) for p in primes], run_time=0.6)
            self.play(*[nc[p - 9][0].animate.set_stroke(CORAL, 4) for p in (9, 15)], run_time=0.4)
        r = frac_eq("P(prime)", "4", "11", 40, INK).move_to([0, -1.8, 0])
        with self.say("So the probability is four by eleven."):
            self.play(FadeIn(r, scale=0.9), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2025  ·  Exam-1  ·  Q31  ·  3 marks", ["A box contains 20 cards numbered from 1 to 20. One card is drawn randomly from the box. Find the probability of getting a card bearing (i) a perfect square number (ii) a number which is divisible by both 2 and 3."], LAV, y=2.45, size=27)
        show_q(self, g, "Twenty twenty-five, question thirty-one, three marks. Twenty cards numbered one to twenty. Find the probability of a perfect square, and of a number divisible by both two and three.", think=6)
        nc = numcards(1, 20, 0.5, 0.6, 22, cols=10).move_to([3.2, -0.4, 0])
        self.play(FadeIn(nc), run_time=0.6)
        sq = [1, 4, 9, 16]
        with self.say("Perfect squares up to twenty: one, four, nine and sixteen. Don't forget one: it is one squared. Four squares."):
            self.play(*[nc[s - 1][0].animate.set_fill(AMBER, 0.8) for s in sq], run_time=0.6)
            l1 = steps_col(["(i)  squares 1, 4, 9, 16:   4/20 = 1/5"], x=-6.3, y=0.2, size=26, hl={0})
            self.play(FadeIn(l1), run_time=0.5)
        with self.say("Divisible by both two and three means divisible by six. Six, twelve, eighteen. Three numbers."):
            self.play(*[nc[s - 1][0].animate.set_fill(GREEN, 0.8) for s in (6, 12, 18)], run_time=0.6)
            l2 = steps_col(["(ii)  both 2 and 3 → multiples of 6:", "      6, 12, 18:   3/20"], x=-6.3, y=-0.6, size=26, hl={1})
            self.play(FadeIn(l2), run_time=0.5)
        self.play(FadeIn(self.note("Typical step marking: total, each favourable count, each answer. The official key may differ.", MUTED, y=-2.55, size=20)), run_time=0.4)
        self.wait(1.5)
        self.clear_content(0.5)

        g = q_card("Textbook  Exercise 14.1  ·  Q18", ["A box contains 90 discs which are numbered from 1 to 90. If one disc is drawn at random from the box, find the probability that it bears (i) a two-digit number (ii) a perfect square number (iii) a number divisible by 5."], SKY, y=2.45, size=27)
        show_q(self, g, "Exercise question eighteen. Ninety discs numbered one to ninety. Find the probability of a two-digit number, and of a perfect square. Part three is in your practice.", think=4)
        lines = ["Total = 90", "(i)  one-digit: 1 to 9 = 9,   two-digit = 90 − 9 = 81", "P(two-digit) = 81/90 = 9/10", "(ii)  squares: 1, 4, 9, …, 81 = 1² to 9²  →  9", "P(square) = 9/90 = 1/10"]
        narr = ["Ninety discs.", "One to nine are one-digit numbers, nine of them. So two-digit numbers: ninety minus nine, eighty-one.", "Eighty-one by ninety, nine tenths.",
                "Perfect squares: one squared up to nine squared, which is eighty-one. Ten squared is a hundred, too big. So nine squares.", "Nine by ninety, one tenth."]
        solve_block(self, lines, narr, x=-6.0, y=0.85, size=29)
        self.close_part()


# =================================================================== P5 or events, shirts
class P5(AceScene):
    part = (5, "“Or” events and Example 12")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("SSLC 2018  ·  Q20  ·  2 marks", ["A dice numbered 1 to 6 on its faces is rolled once. Find the probability of getting either an even number or multiple of ‘3’ on its top face."], AMBER, y=2.45, size=28)
        show_q(self, g, "Twenty eighteen, question twenty. A die is rolled once. Find the probability of getting an even number or a multiple of three.", think=5)
        dice = VGroup(*[die(i, 0.95) for i in range(1, 7)]).arrange(RIGHT, buff=0.3).move_to([0, 0.25, 0])
        self.play(LaggedStart(*[FadeIn(x) for x in dice], lag_ratio=0.08), run_time=0.7)
        ev = tx("even: 2, 4, 6", 28, SKY, BOLD).move_to([-3.2, -0.75, 0])
        m3 = tx("multiple of 3: 3, 6", 28, LAV, BOLD).move_to([2.8, -0.75, 0])
        with self.say("Even numbers: two, four, six. Multiples of three: three and six."):
            self.play(FadeIn(ev), *[dice[i - 1][0].animate.set_stroke(SKY, 6) for i in (2, 4, 6)], run_time=0.5)
            self.play(FadeIn(m3), *[dice[i - 1][0].animate.set_stroke(LAV, 6) for i in (3, 6)], run_time=0.5)
        with self.say("'Or' means either one. Join the lists, but count six only once! Two, three, four, six: four favourable outcomes. Not five."):
            u = tx("even OR multiple of 3:  {2, 3, 4, 6}  →  4 outcomes", 30, AMBER, BOLD).move_to([0, -1.5, 0])
            self.play(FadeIn(u), run_time=0.5)
            self.play(Indicate(dice[5], color=AMBER), run_time=0.7)
        r = frac_eq("P", "4", "6", 38, INK, frac("2", "3", 38, AMBER)).move_to([0, -2.4, 0])
        with self.say("So the probability is four sixths, which is two thirds."):
            self.play(FadeIn(r), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 12", ["A carton has 100 shirts: 88 good, 8 with minor defects and 4 with major defects. Jimmy accepts only good shirts; Sujatha rejects only shirts with major defects. One shirt is drawn at random. What is the probability that it is (i) acceptable to Jimmy? (ii) acceptable to Sujatha?"], TEAL, y=2.45, size=26)
        show_q(self, g, "Example twelve. A hundred shirts: eighty-eight good, eight with minor defects, four with major defects. Jimmy accepts only good shirts. Sujatha rejects only major defects. Find the probability a random shirt is acceptable to each.", think=5)
        sh = VGroup(*[Square(0.2, stroke_width=0, fill_color=(GREEN if i < 88 else AMBER if i < 96 else CORAL), fill_opacity=0.9) for i in range(100)]).arrange_in_grid(10, 10, buff=0.05).scale(0.85).move_to([4.5, -1.2, 0])
        self.play(FadeIn(sh), run_time=0.6)
        lines = ["100 equally likely outcomes", "(i)  Jimmy: good only = 88   →   88/100 = 0.88", "(ii)  Sujatha: good OR minor = 88 + 8 = 96", "P = 96/100 = 0.96"]
        narr = ["A hundred equally likely outcomes.", "Jimmy accepts only the eighty-eight good ones. Eighty-eight by a hundred, zero point eight eight.",
                "Sujatha accepts good shirts or minor defects. Eighty-eight plus eight, ninety-six.", "Zero point nine six. Read who accepts what very carefully!"]
        solve_block(self, lines, narr, x=-6.3, y=0.7, size=27)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 14.1 Q14", "52 cards: P(jack of hearts)? P(a spade)? P(queen of diamonds)?", "13 spades"),
              ("Ex 14.1 Q18", "Discs 1 to 90: P(number divisible by 5)?", "5, 10, …, 90"),
              ("Model", "Cards 1 to 25: P(prime number)?", "list the primes"),
              ("Model", "Bag: 4 red, 6 green, 5 yellow. P(green)? P(not yellow)?", "total 15"),
              ("Model", "Cards 1 to 30: P(divisible by both 3 and 5)?", "multiples of 15"),
              ("Model", "52 cards: P(a black card that is not a face card)?", "26 − 6")]
        practice_board(self, "textbook + ACE model questions", qs,
                       "Six practice questions: two from your textbook and four ACE model questions in board style. Pause and solve. Answers next.", hold=10)
        self.clear_content(0.5)
        answer_rows(self, [("Q14", "1/52,   13/52 = 1/4,   1/52"), ("Q18", "18/90 = 1/5"), ("Model", "2, 3, 5, 7, 11, 13, 17, 19, 23:  9/25"),
                           ("Model", "6/15 = 2/5,   10/15 = 2/3"), ("Model", "15, 30:  2/30 = 1/15"), ("Model", "20/52 = 5/13")],
                    "Answers. One by fifty-two, one quarter, one by fifty-two. One fifth. Nine primes, so nine by twenty-five. Two fifths and two thirds. One fifteenth. And twenty black non-face cards: five thirteenths.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Deck", "52 cards · 4 suits · 26 red · 4 aces · 12 face cards", AMBER),
                   ("Count", "numbers a to b:  b − a + 1", SKY),
                   ("Squares", "1 is a perfect square; list 1, 4, 9, 16, …", LAV),
                   ("“Or”", "join the lists, count shared outcomes once", TEAL),
                   ("Both 2 and 3", "means multiples of 6", GREEN)],
                  ["Quick recap.", "Know the deck: fifty-two cards, four suits, twenty-six red, four aces, twelve face cards.",
                   "Cards from a to b: there are b minus a plus one.", "One counts as a perfect square.",
                   "For 'or', join the lists and count shared outcomes only once.", "Divisible by both two and three means divisible by six."],
                  "NEXT VIDEO", "Ch 14 · Video 4:  Two Coins and Two Dice", "The 36-outcome grid, sums, and “at least one”",
                  "Next time: two coins, two dice, and the thirty-six outcome grid. See you there!")
