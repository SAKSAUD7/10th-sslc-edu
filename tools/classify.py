"""Keyword-rule mapping of exam questions to the 2026-27 textbook chapters/sections.
Rules are ordered; first match wins. Every auto-mapping is marked
'auto (keyword rule)' and must be treated as partially verified."""
import re

CH = {1: 'Real Numbers', 2: 'Polynomials', 3: 'Pair of Linear Equations in Two Variables',
      4: 'Quadratic Equations', 5: 'Arithmetic Progressions', 6: 'Triangles', 7: 'Coordinate Geometry',
      8: 'Introduction to Trigonometry', 9: 'Some Applications of Trigonometry', 10: 'Circles',
      11: 'Areas Related to Circles', 12: 'Surface Areas and Volumes', 13: 'Statistics', 14: 'Probability'}

# (pattern, chapter or label, section/topic)
RULES = [
 # topics not in the 2026-27 textbook (old KTBS syllabus up to ~2019, or deleted in rationalisation)
 (r'(?-i:\bn\s*\(\s*A|A\s*∪|A\s*∩|\bU\s*=\s*\{)|\bsets?\b|\bunion\b|intersection of|Venn|distributive', 'OLD', 'Sets (not in 2026-27 textbook)'),
 (r'permutation|combination|\bnPr|\bnCr|diagonals|handshake|\bfactorial|\bn\s*!|\d\s*!', 'OLD', 'Permutations and Combinations (not in 2026-27 textbook)'),
 (r'geometric progression|\bG\.?P\b|geometric mean|harmonic|\bH\.?P\b', 'OLD', 'Geometric/Harmonic Progression (not in 2026-27 textbook)'),
 (r'network|Euler|nodes|graph theory|traversable', 'OLD', 'Graph theory / networks (not in 2026-27 textbook)'),
 (r'standard deviation|variance|coefficient of variation|assumed mean', 'OLD', 'Statistics: dispersion (not in 2026-27 textbook)'),
 (r'surd|rationali[sz]', 'OLD', 'Surds (not in 2026-27 textbook)'),
 (r'\bconstruct|draw (a|two) |common tangent|draw a (pair of )?tangent|divide a line segment|ogive|less than type|more than type', 'OLD', 'Constructions / ogives (removed in rationalised textbook)'),
 (r'remainder theorem|division algorithm|synthetic division|divide .* by|quotient and remainder', 'OLD', 'Polynomial division (not in 2026-27 textbook)'),
 (r'Euclid.?s division|division lemma', 'OLD', "Euclid's division lemma (removed in rationalised textbook)"),
 (r'matri', 'OLD', 'Matrices (not in syllabus)'),
 (r'slope|inclination|y-intercept|equation of (a|the) (straight )?line', 'OLD', 'Slope / equation of a line (not in 2026-27 textbook)'),
 (r'plan\b|surveyor|field work', 'OLD', "Surveyor's field-book plan (not in 2026-27 textbook)"),
 (r'touch each other|congruent circles|concentric|chord', 'OLD', 'Circle properties from old syllabus (touching circles, chords)'),
 (r'terminating|non-?terminating|2\s*n\s*×\s*5\s*m', 'OLD', 'Terminating decimals (removed in rationalised textbook)'),
 (r'graphically', 'OLD', 'Graphical solution of quadratic (old syllabus) – check'),
 (r'heated|temperature', 'OLD', 'Old-syllabus word problem – check'),
 # AP
 (r'arithmetic (progression|series)|series .* terms|(?-i:\bA\.P\.|\bAP\b)(?!\s*=)|common difference|\bTn\b|T\s*n\s*=|(?-i:\ba\s*n\s*=)|\bn\s*th term|\bnth term|(?-i:\bS\s*n\b)|sum of (the )?first \d+|sum of first n|terms of the|consecutive terms|are in (an )?arithmetic', 5, None),
 # trig applications
 (r'angle of elevation|angle of depression|height of (the )?(tower|building|pole|tree)|observer|light ?house', 9, '9.1 Heights and Distances'),
 (r'\b(sin|cos|tan|cot|sec|cosec)\b|\b(sin|cos|tan|cot|sec|cosec)\s*(θ|α|A|\d)|trigonometric', 8, None),
 # coordinate
 (r'distance between the points|co-?ordinates?|mid-?point of the line|section formula|divides the line|origin|\(\s*-?\d+\s*,\s*-?\d+\s*\)|x-axis|y-axis', 7, None),
 # circles & areas related to circles
 (r'sector|segment of|arc|minor|major|minute hand|quadrant', 11, '11.1 Areas of Sector and Segment of a Circle'),
 (r'tangent', 10, None),
 # surface area / volume
 (r'cylinder|cone|sphere|hemisphere|frustum|cuboid|\bcube\b|volume|surface area|recast|melted|solid', 12, None),
 # probability
 (r'P\s*\(\s*A|probab|dice|\bdie\b|\bcoins?\b|cards?\b|random|event|outcome|sample space|drawn at random', 14, None),
 # statistics
 (r'\bmean\b|median|\bmode\b|modal|frequency|class[- ]interval|cumulative|observations|scores', 13, None),
 # triangles
 (r'similar|triangle|∆|Δ|thales|basic proportionality|pythagoras|\|\||parallel to|hypotenuse|equiangular|AAA|SAS|SSS', 6, None),
 # polynomials (checked before quadratic equations)
 (r'polynomial', 2, None),
 # quadratic
 (r'quadratic equation|area of the (playground|field)|twice the square|length .* breadth|speed|km/h|discriminant|nature of (the )?roots|roots of|real roots|equal roots|x\s*2\s*[+–-]|x\s*²', 4, None),
 # linear equations
 (r'solve\s*:?\s*\d*\s*x\s*[+–-]\s*\d*\s*y|pair of linear|linear equations|coincident|consistent|inconsistent|intersecting lines|parallel lines|elimination|substitution|a1|b1|c1|two variables|solve:?\s*\w*\s*\d*x\s*[+–-]', 3, None),
 # polynomials
 (r'polynomial|zeroes|zeros of|degree of', 2, None),
 # real numbers
 (r'2\s*m\s*×\s*5|HCF|LCM|H\.C\.F|L\.C\.M|irrational|prime factori|fundamental theorem of arithmetic|composite|prime', 1, None),
]

SECTION_RULES = {
 1: [(r'irrational', '1.3 Revisiting Irrational Numbers'), (r'.', '1.2 The Fundamental Theorem of Arithmetic')],
 2: [(r'sum and product|sum of (the )?zeroes|product of (the )?zeroes|find a quadratic polynomial|relationship between|α|β', '2.3 Relationship between Zeroes and Coefficients'),
     (r'graph|figure', '2.2 Geometrical Meaning of the Zeroes'), (r'.', '2.1/2.2 Polynomials and zeroes')],
 3: [(r'graph|graphically|draw', '3.2 Graphical Method'), (r'a1|ratio|coincident|consistent|parallel|intersect', '3.2 Consistency via coefficient ratios'),
     (r'.', '3.3 Algebraic Methods (substitution/elimination)')],
 4: [(r'discriminant|nature|real roots|equal roots', '4.4 Nature of Roots'), (r'standard form|is a quadratic|quadratic equation in the following|which of the following', '4.2 Quadratic Equations (form)'),
     (r'.', '4.3 Solution by Factorisation / word problems')],
 5: [(r'sum|(?-i:S\s*n\b|S\s*\d)', '5.4 Sum of First n Terms of an AP'), (r'nth|n th|\d+\s*(st|nd|rd|th) term|T\s*n|a\s*n\s*=|term of|which term', '5.3 nth Term of an AP'),
     (r'.', '5.2 Arithmetic Progressions (a, d, identifying an AP)')],
 6: [(r'area', '6.4/areas of similar triangles (check: theorem removed in rationalisation?)'), (r'thales|basic proportionality|parallel to|\|\|', '6.3 Similarity / Basic Proportionality Theorem'),
     (r'.', '6.3–6.4 Similarity of triangles and criteria')],
 7: [(r'divid|ratio|mid-?point|section', '7.3 Section Formula'), (r'.', '7.2 Distance Formula')],
 8: [(r'identit|prove|1\s*[+–-]|sec\s*2|tan\s*2|sin\s*2|cos\s*2', '8.4 Trigonometric Identities'), (r'30|45|60|90|0°', '8.3 Trigonometric Ratios of Specific Angles'),
     (r'.', '8.2 Trigonometric Ratios')],
 10: [(r'number of tangents|from an external|length of (the )?tangents?|equal', '10.3 Number of Tangents from a Point'), (r'.', '10.2 Tangent to a Circle')],
 12: [(r'.', '12.x Surface areas/volumes of combinations of solids')],
 13: [(r'mode|modal', '13.x Mode of grouped data'), (r'median', '13.x Median of grouped data'), (r'mean', '13.x Mean of grouped data'), (r'.', '13.x Statistics')],
 14: [(r'.', '14.1 Probability – a theoretical approach')],
}

def classify(text):
    t = text
    for pat, ch, topic in RULES:
        if re.search(pat, t, re.I):
            if ch == 'OLD':
                return 'Not in 2026-27 textbook', topic
            if topic is None:
                for sp, st in SECTION_RULES.get(ch, [(r'.', '')]):
                    if re.search(sp, t, re.I):
                        topic = st; break
            return f'Ch {ch}: {CH[ch]}', topic
    return 'Topic mapping requires manual review', ''
