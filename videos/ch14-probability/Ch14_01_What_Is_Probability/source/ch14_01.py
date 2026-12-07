import sys
sys.path.insert(0, "/tmp/ace/c14")
from p14 import *


# =================================================================== P0
class P0(AceScene):
    def construct(self):
        ace_intro(self, "CHAPTER 14  ·  VIDEO 1", "Measuring chance:", "What Is Probability?",
                  "Welcome to ACE. Will it rain tomorrow? Will your team win the toss? Probability is the maths of chance, and in this chapter we learn to measure it with a number.",
                  ["Fair coins, fair dice, equally likely", "The probability formula", "Textbook Examples 1, 2 and 3",
                   "Sure events and impossible events", "Why 0 ≤ P(E) ≤ 1", "Board one-markers, and practice"],
                  [("First, what 'fair' and 'equally likely' mean. Then the formula that turns chance into a number.", 2),
                   ("We'll solve your textbook examples, and meet sure and impossible events.", 2),
                   ("Then why every probability lies between zero and one, the one-mark board questions, and practice.", 2)])


# =================================================================== P1 equally likely
class P1(AceScene):
    part = (1, "Fair, random, equally likely")

    def construct(self):
        self.backdrop()
        self.open_part()
        c = coin("H", 0.9).move_to([-3.2, 0.6, 0])
        with self.say("Let's toss a coin. The textbook says a coin is 'fair', or 'unbiased', when it is perfectly symmetrical, so there is no reason for one side to come up more often than the other."):
            self.play(FadeIn(c, scale=0.6), run_time=0.6)
            for k in range(4):
                face = "T" if k % 2 == 0 else "H"
                self.play(c.animate.stretch(0.05, 0).shift(UP * 0.4), run_time=0.15)
                nc = coin(face, 0.9).move_to(c.get_center()).stretch(0.05, 0)
                c.become(nc)
                self.play(c.animate.stretch(20, 0).shift(DOWN * 0.4), run_time=0.15)
                self.sfx("tick", -18)
        outs = VGroup(coin("H", 0.5), coin("T", 0.5)).arrange(RIGHT, buff=0.6).move_to([2.8, 0.9, 0])
        lab = tx("2 outcomes, equally likely", 28, INK, BOLD).next_to(outs, DOWN, buff=0.35)
        with self.say("A toss has two possible outcomes: head or tail. And because the coin is fair, each is just as likely as the other. We say the outcomes are equally likely."):
            self.play(LaggedStart(*[FadeIn(o, scale=0.6) for o in outs], lag_ratio=0.3), run_time=0.8)
            self.play(FadeIn(lab), run_time=0.4)
        self.clear_content(0.5)

        dice = VGroup(*[die(i, 0.95) for i in range(1, 7)]).arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
        lab = tx("A fair die: 6 equally likely outcomes", 32, INK, BOLD).move_to([0, -0.1, 0])
        with self.say("Same with a die. For us, a die always means a fair die. It has six outcomes: one, two, three, four, five, six. Each one is equally likely."):
            self.play(LaggedStart(*[FadeIn(d, shift=DOWN * 0.3) for d in dice], lag_ratio=0.15), run_time=1.4)
            self.play(FadeIn(lab), run_time=0.4)
        self.clear_content(0.5)

        # bag: not equally likely
        bag = RoundedRectangle(corner_radius=0.5, width=3.4, height=2.6, stroke_color=MUTED, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([-3.2, 0.2, 0])
        balls = VGroup(*[ball(CORAL) for _ in range(4)], ball(SKY)).arrange_in_grid(2, 3, buff=0.25).move_to(bag)
        t1 = VGroup(tx("Outcome “red” vs “blue”?", 28, INK, BOLD), tx("NOT equally likely (4 red, 1 blue)", 26, CORAL, SEMIBOLD),
                    tx("But each single ball?", 28, INK, BOLD), tx("equally likely to be drawn ✓", 26, GREEN, SEMIBOLD)).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([2.6, 0.2, 0])
        with self.say("But careful. A bag has four red balls and one blue ball. Are 'red' and 'blue' equally likely? No! Red is much more likely."):
            self.play(FadeIn(bag), LaggedStart(*[FadeIn(b, scale=0.5) for b in balls], lag_ratio=0.15), run_time=1.2)
            self.play(FadeIn(t1[0]), FadeIn(t1[1]), run_time=0.6)
        with self.say("However, each single ball is equally likely to be drawn. In this chapter, we always assume outcomes like these, which are equally likely."):
            self.play(FadeIn(t1[2]), FadeIn(t1[3]), run_time=0.6)
        self.close_part()


# =================================================================== P2 formula
class P2(AceScene):
    part = (2, "The probability formula")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Event E: “getting a number greater than 4”", 34, INK, BOLD).move_to([0, 2.5, 0])
        dice = VGroup(*[die(i, 0.95) for i in range(1, 7)]).arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
        with self.say("An event is something that may or may not happen. Take the event E: getting a number greater than four, when a die is thrown."):
            self.play(FadeIn(hd, shift=DOWN * 0.2), run_time=0.5)
            self.play(LaggedStart(*[FadeIn(d) for d in dice], lag_ratio=0.1), run_time=0.8)
        boxes = VGroup(*[SurroundingRectangle(dice[i], color=GREEN, buff=0.08, corner_radius=0.12, stroke_width=5) for i in (4, 5)])
        with self.say("Which outcomes make E happen? Only five and six. These are the outcomes favourable to E."):
            self.play(*[Create(b) for b in boxes], run_time=0.6)
            self.sfx("pop", -12)
        c1 = tx("favourable: 2", 30, GREEN, BOLD).move_to([-2.5, -0.1, 0])
        c2 = tx("all possible: 6", 30, SKY, BOLD).move_to([2.5, -0.1, 0])
        with self.say("So: two favourable outcomes, out of six possible outcomes."):
            self.play(FadeIn(c1), FadeIn(c2), run_time=0.6)
        f = p_formula(36).move_to([0, -1.05, 0])
        with self.say("And that's exactly the definition of probability. P of E equals the number of outcomes favourable to E, divided by the number of all possible outcomes."):
            self.play(Write(f), run_time=1.4)
        res = frac_eq("P(number > 4)", 2, 6, 36, INK, frac(1, 3, 34, AMBER)).move_to([0, -2.1, 0])
        with self.say("So the probability of getting a number greater than four is two by six, which is one third. That's textbook example three, part one."):
            self.play(FadeIn(res, shift=UP * 0.2), run_time=0.6)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        fb = p_formula(44).move_to([0, 0.9, 0])
        box = SurroundingRectangle(fb, color=TEAL, buff=0.35, corner_radius=0.2, stroke_width=4)
        note = VGroup(tx("Theoretical (classical) probability", 28, TEAL, BOLD),
                      tx("assumes the outcomes are equally likely  ·  given by Laplace, 1795", 24, MUTED)).arrange(DOWN, buff=0.15).move_to([0, -1.2, 0])
        with self.say("Write this formula at the top of every probability answer. It's called the theoretical, or classical, probability, and it assumes the outcomes are equally likely. It was given by the French mathematician Laplace, in seventeen ninety-five."):
            self.play(FadeIn(fb), Create(box), run_time=0.8)
            self.play(FadeIn(note), run_time=0.5)
            self.sfx("chime", -12)
        self.close_part()


# =================================================================== P3 examples
class P3(AceScene):
    part = (3, "Textbook Examples 1, 2, 3")

    def construct(self):
        self.backdrop()
        self.open_part()
        g = q_card("Textbook  Example 1", ["Find the probability of getting a head when a coin is tossed once. Also find the probability of getting a tail."], AMBER, y=2.5, size=28)
        show_q(self, g, "Example one. Find the probability of getting a head when a coin is tossed once. Also find the probability of getting a tail.")
        lines = ["Possible outcomes: H, T   →   2", "E = getting a head:  favourable 1   →   P(E) = 1/2", "F = getting a tail:  favourable 1   →   P(F) = 1/2"]
        narr = ["Possible outcomes: head and tail. That's two.", "For a head, one outcome is favourable. So P of head is one by two.", "Similarly, P of tail is one by two."]
        solve_block(self, lines, narr, x=-5.8, y=1.2, size=31, hl_last=False)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 2", ["A bag contains a red ball, a blue ball and a yellow ball, all of the same size. Kritika takes out a ball without looking. What is the probability that she takes out the (i) yellow ball? (ii) red ball? (iii) blue ball?"], LAV, y=2.45, size=26)
        show_q(self, g, "Example two. A bag has one red, one blue and one yellow ball. Kritika takes out one without looking. Find the probability of yellow, red and blue.")
        bs = VGroup(ball(CORAL, 0.4), ball(SKY, 0.4), ball(AMBER, 0.4)).arrange(RIGHT, buff=0.6).move_to([3.6, -0.6, 0])
        self.play(LaggedStart(*[FadeIn(b, scale=0.5) for b in bs], lag_ratio=0.2), run_time=0.8)
        lines = ["Possible outcomes = 3", "P(Y) = 1/3,   P(R) = 1/3,   P(B) = 1/3", "P(Y) + P(R) + P(B) = 1"]
        narr = ["There are three possible outcomes.", "Each colour has just one favourable outcome, so each probability is one third.",
                "Notice: one third plus one third plus one third is one."]
        solve_block(self, lines, narr, x=-5.8, y=0.6, size=31)
        note = tx("An event with only ONE outcome is an elementary event.  The elementary events of an experiment add up to 1.", 22, SKY, SEMIBOLD)
        note.scale_to_fit_width(12.4).move_to([0, -2.35, 0])
        with self.say("An event with only one outcome is called an elementary event. And the probabilities of all the elementary events of an experiment always add up to one."):
            self.play(FadeIn(note), run_time=0.5)
        self.clear_content(0.5)

        g = q_card("Textbook  Example 3", ["Suppose we throw a die once. (i) What is the probability of getting a number greater than 4? (ii) What is the probability of getting a number less than or equal to 4?"], SKY, y=2.45, size=27)
        show_q(self, g, "Example three. A die is thrown once. Find the probability of a number greater than four, and of a number less than or equal to four. You already know part one. Try part two.", think=5)
        dice = VGroup(*[die(i, 0.8) for i in range(1, 7)]).arrange(RIGHT, buff=0.25).move_to([0, 0.15, 0])
        self.play(FadeIn(dice), run_time=0.4)
        g1 = VGroup(*[SurroundingRectangle(dice[i], color=GREEN, buff=0.06, stroke_width=4) for i in (4, 5)])
        g2 = VGroup(*[SurroundingRectangle(dice[i], color=LAV, buff=0.06, stroke_width=4) for i in range(4)])
        lines = ["(i)  favourable: 5, 6   →   P(E) = 2/6 = 1/3", "(ii)  favourable: 1, 2, 3, 4   →   P(F) = 4/6 = 2/3", "P(E) + P(F) = 1/3 + 2/3 = 1"]
        sb = steps_col(lines, x=-5.0, y=-0.75, size=30, hl={2})
        with self.say("Part one: five and six, so two by six, one third."):
            self.play(Create(g1), FadeIn(sb[0]), run_time=0.6)
        with self.say("Part two: one, two, three and four. Four by six, which is two thirds."):
            self.play(Create(g2), FadeIn(sb[1]), run_time=0.6)
        with self.say("And look: one third plus two thirds is one again. Hold that thought, it's the big idea of the next video!"):
            self.play(FadeIn(sb[2]), run_time=0.5)
            self.sfx("chime", -12)
        self.close_part()


# =================================================================== P4 sure & impossible
class P4(AceScene):
    part = (4, "Sure and impossible events")

    def construct(self):
        self.backdrop()
        self.open_part()
        dice = VGroup(*[die(i, 0.8) for i in range(1, 7)]).arrange(RIGHT, buff=0.25).move_to([0, 2.2, 0])
        self.play(FadeIn(dice), run_time=0.4)
        q1 = tx("P(getting 8)?", 32, INK, BOLD).move_to([-3.4, 1.0, 0])
        a1 = VGroup(tx("no face shows 8  →  0 favourable", 24, MUTED), frac_eq("P", 0, 6, 32, INK, tx("0", 36, CORAL, BOLD)), chip("IMPOSSIBLE EVENT", CORAL, 22)).arrange(DOWN, buff=0.25).move_to([-3.4, -0.6, 0])
        with self.say("What is the probability of getting an eight on a die? No face shows eight, so there are zero favourable outcomes. Zero by six is zero."):
            self.play(FadeIn(q1), run_time=0.4)
            self.play(FadeIn(a1[0]), FadeIn(a1[1]), run_time=0.6)
        with self.say("An event that cannot happen is an impossible event. Its probability is zero."):
            self.play(FadeIn(a1[2], scale=0.8), run_time=0.4)
            self.sfx("wrong", -16)
        q2 = tx("P(number less than 7)?", 32, INK, BOLD).move_to([3.4, 1.0, 0])
        a2 = VGroup(tx("every face is less than 7  →  6 favourable", 24, MUTED), frac_eq("P", 6, 6, 32, INK, tx("1", 36, GREEN, BOLD)), chip("SURE EVENT", GREEN, 22)).arrange(DOWN, buff=0.25).move_to([3.4, -0.6, 0])
        with self.say("Now, the probability of a number less than seven. Every face is less than seven! So all six outcomes are favourable: six by six, one."):
            self.play(FadeIn(q2), run_time=0.4)
            self.play(FadeIn(a2[0]), FadeIn(a2[1]), run_time=0.6)
        with self.say("An event that is certain to happen is a sure, or certain, event. Its probability is one."):
            self.play(FadeIn(a2[2], scale=0.8), run_time=0.4)
            self.sfx("correct", -14)
        self.clear_content(0.5)

        # scale 0..1
        hd = tx("Every probability lives between 0 and 1", 38, INK, BOLD).move_to([0, 2.5, 0])
        nl = NumberLine(x_range=[0, 1, 0.25], length=11, include_numbers=False, color=MUTED, stroke_width=4).move_to([0, 0.6, 0])
        labs = VGroup(*[tx(s, 26, INK, BOLD).next_to(nl.n2p(v), DOWN, buff=0.25) for v, s in [(0, "0"), (0.25, "¼"), (0.5, "½"), (0.75, "¾"), (1, "1")]])
        ends = VGroup(tx("impossible", 24, CORAL, BOLD).next_to(nl.n2p(0), UP, buff=0.3), tx("sure", 24, GREEN, BOLD).next_to(nl.n2p(1), UP, buff=0.3),
                      tx("even chance", 22, SKY, BOLD).next_to(nl.n2p(0.5), UP, buff=0.3))
        with self.say("So every probability lives on this scale. Zero means impossible, one means sure, and one half means an even chance, like a coin toss."):
            self.play(FadeIn(hd), Create(nl), FadeIn(labs), run_time=1.0)
            self.play(FadeIn(ends), run_time=0.6)
        why = VGroup(tx("favourable ≤ all possible", 28, INK, SEMIBOLD), tx("0  ≤  P(E)  ≤  1", 44, AMBER, HEAVY)).arrange(DOWN, buff=0.3).move_to([0, -1.6, 0])
        with self.say("Why? The favourable outcomes can never be more than all the possible outcomes. So the fraction is at least zero, and at most one. P of E is between zero and one."):
            self.play(FadeIn(why[0]), run_time=0.5)
            self.play(FadeIn(why[1], scale=0.8), run_time=0.6)
            self.sfx("chime", -12)
        self.clear_content(0.5)

        g = mcq_card("Textbook  Exercise 14.1  ·  Q4", ["Which of the following cannot be the probability of an event?"], ["2/3", "−1.5", "15%", "0.7"], AMBER, y=1.2)
        show_mcq(self, g, "Use that rule. Exercise fourteen point one, question four. Which of these cannot be the probability of an event?", think=4)
        with self.say("Minus one point five is less than zero. A probability can never be negative. So the answer is B. Fifteen percent is fine: it's zero point one five."):
            mark_option(self, g, 1, True)
        self.close_part()


# =================================================================== P5 board
class P5(AceScene):
    part = (5, "Board one-markers")

    def construct(self):
        self.backdrop()
        self.open_part()
        hd = tx("Probability in the board exam", 38, INK, BOLD).move_to([0, 2.55, 0])
        sub = tx("Chapter 14 appeared in 10 of the 12 board papers checked (2015–2026).", 26, MUTED).move_to([0, 1.85, 0])
        bl = tx("2026–27 blueprint (KSEAB): 1 one-mark + 1 three-mark question = 4 marks", 26, AMBER, SEMIBOLD).move_to([0, 1.2, 0])
        with self.say("How important is this chapter? In the twelve board papers we checked, probability appeared in ten. The twenty twenty-six to twenty-seven blueprint gives it four marks: one one-mark question and one three-mark question. That's past evidence and the official blueprint, not a prediction of the exact questions."):
            self.play(FadeIn(hd), FadeIn(sub), run_time=0.6)
            self.play(FadeIn(bl), run_time=0.5)
        self.clear_content(0.5)

        g = mcq_card("SSLC 2026  ·  Exam-1  ·  Q1  ·  1 mark", ["The probability of an impossible event is"], ["1", "0", "1.5", "−1"], AMBER, y=1.3)
        show_mcq(self, g, "Twenty twenty-six, question one. The probability of an impossible event is?", think=3)
        with self.say("Zero. Option B."):
            mark_option(self, g, 1, True)
        n = tx("Same question in 2025 (Q12): “Write the probability of an impossible event.”  Answer: 0", 24, SKY, SEMIBOLD).move_to([0, -1.2, 0])
        with self.say("And the same question was asked in twenty twenty-five, question twelve, without options. The answer is zero."):
            self.play(FadeIn(n), run_time=0.5)
        self.clear_content(0.5)

        g = mcq_card("SSLC 2024  ·  Exam-1  ·  Q4  ·  1 mark", ["The probability of a sure event is"], ["1", "0", "−1", "1.5"], LAV, y=1.3)
        show_mcq(self, g, "Twenty twenty-four, question four. The probability of a sure event is?", think=3)
        with self.say("One. Option A."):
            mark_option(self, g, 0, True)
        self.clear_content(0.5)

        g = q_card("SSLC 2017  ·  Q12  ·  1 mark", ["A fair coin is tossed once. Find the probability that head occurs."], SKY, y=1.8, size=30)
        show_q(self, g, "Twenty seventeen, question twelve. A fair coin is tossed once. Find the probability that head occurs.", think=3)
        a = tx("P(head) = 1/2", 40, GREEN, BOLD).move_to([0, -0.2, 0])
        with self.say("One favourable outcome out of two. One half."):
            self.play(FadeIn(a, scale=0.9), run_time=0.5)
            self.sfx("correct", -12)
        self.clear_content(0.5)

        g = q_card("SSLC 2015  ·  Q19  ·  2 marks", ["An unbiased cubical die whose faces are numbered 1 to 6 is rolled once. Find the probability of getting a square number on the top face."], AMBER, y=2.4, size=28)
        show_q(self, g, "And a two-marker from twenty fifteen. A die is rolled once. Find the probability of getting a square number.", think=6)
        dice = VGroup(*[die(i, 0.8) for i in range(1, 7)]).arrange(RIGHT, buff=0.25).move_to([0, -1.3, 0])
        self.play(FadeIn(dice), run_time=0.4)
        lines = ["Possible outcomes: 1 to 6   →   6", "Square numbers: 1, 4   →   2 favourable", "P(square) = 2/6 = 1/3"]
        narr = ["Six possible outcomes.", "Which faces are square numbers? One, which is one squared, and four, which is two squared. Two favourable outcomes.", "So the probability is two by six, one third."]
        boxes = VGroup(*[SurroundingRectangle(dice[i], color=GREEN, buff=0.06, stroke_width=4) for i in (0, 3)])
        sb = solve_block(self, lines[:1], narr[:1], x=-6.0, y=0.9, size=30, hl_last=False)
        with self.say(narr[1]):
            l2 = steps_col([lines[1]], x=-6.0, y=0.25, size=30)
            self.play(Create(boxes), FadeIn(l2), run_time=0.6)
        with self.say(narr[2]):
            l3 = steps_col([lines[2]], x=-6.0, y=-0.4, size=30, hl={0})
            self.play(FadeIn(l3), run_time=0.5)
        trap = tx("Remember: 1 is a square number (1 = 1²)", 26, CORAL, SEMIBOLD).move_to([0, -2.35, 0])
        with self.say("A common mistake is forgetting that one is a square number."):
            self.play(FadeIn(trap), run_time=0.5)
        self.close_part()


# =================================================================== P6 practice
class P6(AceScene):
    part = (6, "Your turn")

    def construct(self):
        self.backdrop()
        self.open_part()
        qs = [("Ex 14.1 Q1", "Complete: P(E) + P(not E) = __ ;  impossible event: __ ;  sure event: __", "think of 0 and 1"),
              ("Ex 14.1 Q6", "A bag has only lemon candies. P(orange candy)?  P(lemon candy)?", "impossible vs sure"),
              ("Ex 14.1 Q12", "An arrow stops at one of 1–8. P(8)? P(odd)? P(greater than 2)? P(less than 9)?", "8 possible outcomes"),
              ("Ex 14.1 Q13", "A die is thrown once. P(prime)? P(between 2 and 6)? P(odd)?", "primes: 2, 3, 5"),
              ("Ex 14.1 Q19", "A die shows letters A, B, C, D, E, A. P(A)? P(D)?", "A is on 2 faces")]
        practice_board(self, "textbook exercise 14.1", qs,
                       "Five questions from exercise fourteen point one. Pause and solve them. Answers next.", hold=10)
        self.clear_content(0.5)
        answer_rows(self, [("Q1", "1;  0, impossible event;  1, sure event"), ("Q6", "0 (impossible) and 1 (sure)"),
                           ("Q12", "1/8,  1/2,  3/4,  1"), ("Q13", "1/2,  1/2 (3, 4, 5),  1/2"), ("Q19", "P(A) = 2/6 = 1/3,  P(D) = 1/6")],
                    "Answers. Question one: one, zero, and one. Question six: zero and one. Question twelve: one eighth, one half, three quarters, and one. Question thirteen: one half each time. And question nineteen: one third for A, one sixth for D.")
        self.close_part()


# =================================================================== P7 recap
class P7(AceScene):
    part = (7, "Recap")

    def construct(self):
        self.backdrop()
        self.open_part()
        ace_outro(self,
                  [("Formula", "P(E) = favourable outcomes ÷ all possible outcomes", TEAL),
                   ("Assume", "outcomes are equally likely (fair coin, fair die)", SKY),
                   ("Range", "0 ≤ P(E) ≤ 1;  never negative, never more than 1", LAV),
                   ("Impossible", "P = 0        Sure / certain:  P = 1", CORAL),
                   ("Elementary", "all elementary events of an experiment add up to 1", AMBER)],
                  ["Quick recap.", "Probability is favourable outcomes divided by all possible outcomes.",
                   "This assumes the outcomes are equally likely.", "Every probability is between zero and one.",
                   "An impossible event has probability zero. A sure event has probability one.",
                   "And the elementary events of an experiment always add up to one."],
                  "NEXT VIDEO", "Ch 14 · Video 2:  Complementary Events", "P(E) + P(not E) = 1",
                  "Next time: the most useful shortcut in probability, P of not E. See you there!")
