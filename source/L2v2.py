from frame2 import *
from diagrams import *

N = 2; TITLE = "Inner vs. Outer: The Mission Selection Board"
LO = "Sort the planets into inner (rocky) and outer (gas giant) groups; compare planets using real decimal data and a bar chart; run a Six Thinking Hats discussion and defend a decision with evidence."
STD = "Identifies major Solar System objects and distinguishes between inner and outer planets"

S = []
LO_SHORT = "Sort the planets into two families and use evidence to choose a mission."
S.append(title_slide(N, TITLE, LO_SHORT, STD, hero=hero_orbits()))
S.append(gameplan_slide([("Quick-fire retrieval", 3), ("Words, goals", 4), ("Reading: Two Families", 8), ("Sort + Planets in a Bowl", 8), ("Bar chart", 8),
                         ("Planet Test + Pluto", 8), ("Venn", 5), ("Six Hats board", 15), ("This month in space", 2), ("Chili + Think Deeper", 10), ("Knight Check", 10), ("Film", 4)], 85,
                        trim="For 60 minutes: Venn as homework, Six Hats board to 10 minutes with a two-minute vote, poster plan at home."))

# p13
S.append(slide("While you wait · Quick-fire retrieval", cols(
    qa("1. Write the 8 planets in order, no peeking at Lesson 1.", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.", num=1) +
    qa("2. Which is bigger: everything in the Solar System combined, or the Sun alone?", "The Sun alone. More than 99% of all the matter in the Solar System is inside it.", num=2) +
    qa("3. One word: what do we call the path an object takes around the Sun?", "Orbit.", num=3),
    card("Start the moment you sit down. Three questions, pen on paper, no talking. When you finish, say your mnemonic silently and check your order.", title="YOUR JOB") +
    card(big("This lesson's question: two families of planets. Which one would you send a mission to, and can you prove it?"), cls="ink"),
    ), kicker="DO NOW · SILENT START · 3 MINUTES", page=13, timer=180,
    strat=("DO NOW", "Same routine every lesson: silent, written, three minutes. Circulate and tick books. Cold Call Q2 to a student who got it right.", "Q1 Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. Q2 A moon orbits a planet; a planet orbits the Sun. Q3 The asteroid belt lies between Mars and Jupiter."),
    bloom=("REMEMBER", "Without notes: name the eight planets in order, say what a moon orbits, and say where the asteroid belt is.", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. A moon orbits a planet. The asteroid belt lies between Mars and Jupiter.")))

S.append(vocab_slide(N, [
    ("inner planets", "Mercury, Venus, Earth and Mars: small, rocky worlds with solid surfaces, close to the Sun.", vocab_icon("inner")),
    ("outer planets", "Jupiter, Saturn, Uranus and Neptune: giants of gas and ice, far from the Sun, all with rings.", vocab_icon("outer")),
    ("terrestrial", "From the Latin for land: a planet with a solid surface you could stand on.", vocab_icon("planet")),
    ("gas giant", "A huge planet made mostly of hydrogen and helium, with no surface to land on. Jupiter and Saturn.", vocab_icon("outer")),
    ("ice giant", "A smaller, colder giant rich in frozen water, ammonia and methane. Uranus and Neptune.", vocab_icon("outer")),
    ("rings", "Billions of separate particles of ice and rock, each one a tiny moon orbiting the planet at its own distance.", vocab_icon("belt")),
    ("core", "The dense centre of a planet, buried thousands of kilometres deep inside the giants.", vocab_icon("solar")),
    ("Six Thinking Hats", "Edward de Bono's routine: six roles, six colors, one decision looked at from six directions.", six_hats_icon()),
    ("dwarf planet", "Round and orbiting the Sun, but it has NOT cleared its path. Pluto and Ceres.", vocab_icon("moon")),
    ], page=13, bloom=("REMEMBER", "Which two words are already in your head from Matter Matters?", "Gas and ice. Gas: particles spread out and moving freely, which is why a gas giant has no surface to land on. Ice: water as a solid, which is what the ice giants are rich in.")))
S.append(goals_slide(N, LO_SHORT, [
    "sort all eight planets into the inner and outer families and name the feature that defines each",
    "say what is true for ALL eight planets, using orbit, gravity and spherical",
    "draw and read a bar chart of planet diameters with an even scale",
    "apply the three-part planet test to decide what counts as a planet",
    "take a hat in the Mission Selection Board and back our decision with numbers from the fact cards",
], page=13))

S.append(slide("Read · Two Families of Planets (1 of 2)", cols(
    reading('<p>The eight planets are not one big family. They are two very different ones, separated by the asteroid belt like neighbors on opposite sides of a river. The four inner planets, Mercury, Venus, Earth, and Mars, are small and rocky. Scientists call them terrestrial planets, from the Latin word for land, because they have solid surfaces you could actually stand on. Stand on Mercury and you would see craters stretching to the horizon. Stand on Mars and red dust would crunch under your boots.</p>'
            '<p>Cross the belt and everything changes. The four outer planets, Jupiter, Saturn, Uranus, and Neptune, are giants made mainly of gas, wrapped around solid cores buried thousands of kilometers deep. Scientists split them once more: Jupiter and Saturn are gas giants, mostly hydrogen and helium, while the colder, smaller Uranus and Neptune, rich in frozen water, ammonia and methane, are called ice giants. You could never stand on Jupiter, because there is nowhere to stand. A spacecraft that tried to land would simply sink into thicker and thicker clouds. To grasp the size difference, consider this: Jupiter is so large that all the other planets combined could fit inside it, with room to spare.</p>',
            title="READ · Two Families of Planets", m="READ IN PAIRS"),
    viewport(gas_giant_cutaway()), ratio="1.15fr 1fr"),
    kicker="KEY READING · PART 1 · 4 MINUTES", page=13, timer=240,
    strat=("READ IN PAIRS", "Partner A reads paragraph one, Partner B paragraph two. Each stops and says the one word they would underline.", "Good underlines: terrestrial, rocky, giants, gas, ice, rings, surface. Push for a science word rather than a feeling word."),
    bloom=("UNDERSTAND", "Why could a spacecraft never 'land' on Jupiter?", "There is no surface. Below the clouds the gas gets thicker and hotter until it turns to liquid metallic hydrogen. A probe would sink and be crushed long before it reached the core.")))

S.append(slide("Read · Two Families of Planets (2 of 2)", cols(
    reading('<p>The outer planets share one more family feature: rings. Saturn\'s are the most famous, bright enough to see with a backyard telescope, but all four gas giants have them. Here is their secret, which we will need again in Lesson 11. Rings look solid from far away, yet they are actually billions of separate particles of ice and rock, each one a tiny moon orbiting the planet at its own distance.</p>', grow=False) +
    card("One sentence: the fact from this reading that surprised you most, and why.", cls="sand", title="✎ STOP AND JOT") +
    qa("Saturn's rings look solid. What are they really?", "Billions of separate particles of ice and rock, each one orbiting Saturn like a tiny moon at its own distance. From far away the particles blur into what looks like a solid disc."),
    viewport(rings_zoom()), ratio="1fr 1.3fr"),
    kicker="KEY READING · PART 2 + STOP AND JOT · 3 MINUTES", page=13, timer=180,
    strat=("STOP AND JOT", "Sixty seconds of silent writing, then Cold Call three students. 'Why did that surprise you?'", "Common surprises: all four giants have rings, not just Saturn; Jupiter has no surface to land on; Uranus and Neptune are mostly ice, not gas."),
    bloom=("ANALYZE", "What separates a gas giant from an ice giant?", "What they are mostly made of. Jupiter and Saturn are mostly hydrogen and helium gas. Uranus and Neptune are rich in frozen water, ammonia and methane, and are smaller and colder.")))

S.append(slide("Check what you read · two families, one river", cols(
    viewport(two_families()),
    qa("From the reading: what separates the two families, and what is it compared to?", "The asteroid belt, like a river between neighbours on opposite sides. Inner planets on one side: small and rocky. Outer planets on the other: giants with rings.") +
    qa("The reading split the outer family once more. Which two are ICE giants, and why?", "Uranus and Neptune: smaller and colder than Jupiter and Saturn, and rich in frozen water, ammonia and methane, instead of being mostly hydrogen and helium.") +
    qa("Which family could you stand on, and what does the reading say would happen on the other?", "Only the inner, terrestrial family. On a giant there is nowhere to stand: a spacecraft would sink into thicker and thicker clouds."),
    ratio="1.5fr 1fr"), kicker="KEY DIAGRAM · AFTER THE READING · 3 MINUTES", page=13, timer=180,
    strat=("COLD CALL", "Books open at page 13. 'Point to the river. Which family is on the Sun's side of it? Where does the reading say that?'", "The inner, terrestrial family (Mercury, Venus, Earth, Mars) is on the Sun's side. The reading says the asteroid belt separates the small rocky planets from the giants."),
    bloom=("UNDERSTAND", "What does terrestrial mean, and which planets are terrestrial?", "From the Latin terra, land: a planet with a solid surface you could stand on. Mercury, Venus, Earth and Mars.")))

S.append(slide("Did you know? · A storm bigger than Earth", cols(
    viewport(great_red_spot()),
    dyk("A storm bigger than Earth", "Jupiter's Great Red Spot is a storm that has been raging for at least 190 years. Today it is about 14,000 km wide, still wider than our whole planet (12,742 km). It is slowly shrinking: in the 1880s it was nearly 40,000 km across. Winds at its edge reach 430 km/h. On a gas giant, there is no land to slow a storm down. Nobody knows exactly why it is red: the color probably comes from chemicals in the clouds broken apart by sunlight. Jupiter spins once every 10 hours, so fast that its storms are stretched into the colored bands you can see through a small telescope.") +
    film("piJXUOZbFmA", "Watch Juno fly over the Great Red Spot · NASA", "1 min"),
    ratio="1.2fr 1fr"), kicker="FACT BREAK · 3 MINUTES", page=13, timer=180,
    strat=("TURN AND TALK", "'Why can a storm on Jupiter last 190 years when storms on Earth last days?'", "No land to slow it down. On Earth, storms lose energy when they cross land; Jupiter has no surface, so the Great Red Spot keeps spinning."),
    bloom=("APPLY", "How does 'no surface' explain a storm that has lasted 190 years?", "On Earth, storms weaken when they cross land, which drags on the wind. Jupiter has no land to slow the Great Red Spot down, so it keeps spinning.")))

# p14
S.append(slide("Do Now · SORT · Complete the comparison", cols(
    table(["Feature", "INNER planets", "OUTER planets"], [["Size", "", ""], ["Made of", "", ""], ["Surface you could stand on?", "", ""], ["Rings?", "", ""], ["Length of year", "", ""], ["Example", "", ""]]) +
    fill("<b>True for ALL eight planets:</b> they all __________ the Sun, held by __________, and they are all roughly __________ in shape."),
    reveal("Reveal the completed table", "<b>Size:</b> small vs giant. <b>Made of:</b> rock and metal vs mainly gas and liquid around a deep core. <b>Surface:</b> yes vs no. <b>Rings:</b> no vs yes, all four. <b>Year:</b> short (0.24 to 1.88 Earth years) vs long (12 to 165 years). <b>Example:</b> Mars vs Jupiter.<br><b>Sentence:</b> they all <b>orbit</b> the Sun, held by <b>gravity</b>, and they are all roughly <b>spherical</b> in shape.", tag="ANSWER KEY") +
    card("The sentence is the point of the lesson: two families, but one Solar System. Every planet orbits the same star, is held by the same force and has the same round shape.", cls="ink", title="WHY THE SENTENCE MATTERS"),
    ratio="1.2fr 1fr"), kicker="SCREEN-FREE WRITTEN WORK · 5 MINUTES", page=14, timer=300,
    strat=("STANDARDIZE THE FORMAT", "One or two words per cell. The 'True for ALL' sentence must use the three science words exactly.", "Model: 'All eight planets orbit the Sun, are held by its gravity, and are round.' Listen for orbit, gravity (or Sun) and planet used correctly."),
    bloom=("ANALYZE", "Which row would a visiting alien find most useful for telling the families apart? Why?", "'Made of' or 'surface you could stand on': rock versus gas and ice is the defining difference. Size helps too. Rings are the weakest clue, because all four giants have them but only Saturn's are easy to see.")))

S.append(slide("Do Now · MODEL · Planets in a Bowl", cols(
    reveal_swap("Reveal the planets", viewport(bowl_model()), viewport(bowl_model(reveal=True))),
    checklist(["I remembered Earth is the 4 mm peppercorn, so Jupiter is 11 times wider.", "I used the diameters from Lesson 1 and divided by Earth's.", "I spotted the two objects that appear twice (a clue: twins!)."]) +
    qa("Worked example: Jupiter", "139.8 ÷ 12.8 = 10.9, so Jupiter is about 11 Earths wide. 11 × 4 mm = 44 mm: the golf ball.") +
    qa("Turn and Talk: the two families jump out of the bowl. Family names, then what makes the difference.", "Inner planets are the tiny seeds; outer planets are the balls. The difference is size: every outer planet is at least 4 times wider than Earth, and no inner planet is wider than Earth."),
    ratio="1.45fr 1fr"), kicker="SCALE MODEL · NUT-FREE · 4 MINUTES", page=14, timer=240,
    strat=("TURN AND TALK", "Two scientists: discuss first, then both write. Be ready to share your PARTNER's idea.", "Jupiter 11 peppercorns wide (about 4.4 cm, a golf ball). The Sun 109 peppercorns wide: 44 cm, a beach ball. The bowl shows size only; the real distances would not fit in the room."),
    bloom=("APPLY", "If Earth were a 4 mm peppercorn, how wide would the Sun be?", "About 44 cm, a beach ball: 109 × 4 mm = 436 mm.")))

S.append(slide("Do Now · GRAPH · Planet diameters", cols(
    reveal_swap("Reveal the finished chart", diameter_bars(), diameter_bars(filled=True)),
    table(["Planet", "Diameter (thousand km)"], [["Mercury", "4.9"], ["Venus", "12.1"], ["Earth", "12.8"], ["Mars", "6.8"], ["Jupiter", "139.8"], ["Saturn", "116.5"], ["Uranus", "50.7"], ["Neptune", "49.2"]], cls="small") +
    checklist(["Both axes are labeled, with units.", "My y-axis scale is even and reaches 140.", "Every bar matches the table exactly.", "My graph has a title."]),
    ratio="1.5fr 1fr"), kicker="DATA SKILL · 8 MINUTES", page=14, timer=480,
    strat=("SHOW CALL", "Project one finished graph under the visualizer: 'Find one thing this graph does exactly right. Now one thing to fix.'", "Exactly right: bars drawn to the scale on the axis, planets in order, a title. To fix: missing units (thousand km), bars not starting at zero, no labels."),
    bloom=("ANALYZE", "What does the shape of the graph say about the two families before you read a single number?", "Four short bars, then four tall bars: two families. The jump comes between Mars and Jupiter, exactly where the asteroid belt sits.")))

# p15
S.append(slide("Did you know? · Saturn would float · and what the graph shouts", cols(
    viewport(saturn_float()),
    dyk("Saturn would float", "Saturn is huge, but it is so light for its size that its density is only 0.69 grams per cubic centimeter, less than water. If you could find a bathtub big enough, Saturn would float in it. Earth, made of rock and iron, would sink straight to the bottom. Saturn is mostly hydrogen and helium, the two lightest gases, and most of the planet is gas and liquid with no solid surface at all. That is also why no probe will ever land on Saturn: there is nothing to land on.") +
    fill("What the graph shouts: the ______________ planets tower over the ______________ planets. The tallest bar is about ______ times the shortest.") +
    reveal("Reveal the sentence", "The <b>outer</b> planets tower over the <b>inner</b> planets. The tallest bar (Jupiter, 139.8) is about <b>29</b> times the shortest (Mercury, 4.9).") +
    card("Choosing a bar chart because planets are separate categories, not a continuous line, is a real graphing decision.", cls="light", title="★ THINK LIKE A REAL SCIENTIST"),
    ratio="1.2fr 1fr"), kicker="FACT BREAK · GRAPH SENTENCE · 4 MINUTES", page=15, timer=240,
    strat=("COLD CALL", "'Why a bar chart and not a line? What is wrong with a line between Mars and Jupiter?'", "Planets are separate things, not a continuous measurement. A line between Mars and Jupiter would suggest a planet of in-between size exists there; there is only the asteroid belt."),
    bloom=("EVALUATE", "Why is a bar chart the right choice here, and when would a line graph be right?", "Planets are separate categories, so bars. A line graph is for something continuous, like temperature through a day, where the points in between mean something.")))

S.append(slide("Do Now · READ YOUR GRAPH · answer from your bars, not the table", cols(
    '<div style="height:100%">' + diameter_bars(filled=True, pluto=True) + '</div>',
    qa("1. Which two planets are almost twins in size? How close are their bars?", "Uranus (50.7) and Neptune (49.2): their bars differ by only 1.5 thousand km, about 3%. Venus (12.1) and Earth (12.8) are a second pair of near twins.", num=1) +
    qa("2. About how many Earths would fit side by side across Jupiter? Show how you used the bars.", "About 11. Earth's bar reaches 12.8; Jupiter's reaches 139.8. 139.8 ÷ 12.8 = 10.9, so eleven Earths line up across Jupiter.", num=2) +
    qa("3. Pluto is 2.4 thousand km across. Draw its bar in pencil. Which bar is closest, and how much taller?", "Mercury's bar is closest (4.9). It is still about twice as tall: 4.9 ÷ 2.4 = 2.04. Pluto is smaller than every planet, and smaller than our Moon.", num=3),
    ratio="1.4fr 1fr"), kicker="GRAPH READING · 5 MINUTES", page=15, timer=300,
    strat=("RIGHT IS RIGHT", "'Show how you used the bars' means a calculation written down, not a guess. Insist on it.", "Model: Jupiter 139.8 ÷ Earth 12.8 ≈ 11, so Jupiter is about 11 Earths wide. Neptune 49.2 ÷ 12.8 ≈ 4."),
    bloom=("EVALUATE", "A student says Pluto's bar proves it should not be a planet. Is size the right test?", "No. Size is not one of the three tests. Mercury is small and is a planet. Pluto fails because it has not cleared its path.")))

# p16
S.append(slide("Extra reading · Giants by the numbers", cols(
    reading("<p>Jupiter is about 11 Earths wide, so 11 Earths could line up across its face, and more than 1,300 Earths could fit inside it. Saturn is so light for its size that it is less dense than water: in a bathtub big enough, it would float. Uranus and Neptune are near twins, each about 4 Earths wide. Mercury, the smallest planet, is less than half as wide as Earth.</p>",
            title="EXTRA READING · Giants by the numbers", m="READ ALOUD", booster="quote one of these numbers in Knight Check 2, question 3, to back up an inner vs outer difference.",
            challenge="circle every number and write beside it what that number measures."),
    stack(qa("11 Earths wide, but 1,300 Earths inside. Why is the second number so much bigger?", "Width grows in one direction, but volume grows in three. A ball 11 times wider holds 11 × 11 × 11 = 1,331 times the volume.") +
    qa("Which number backs up 'outer planets are giants' best?", "1,300 Earths inside Jupiter is the most dramatic. For Knight Check Q3, pair it with a diameter from the data table."), viewport(planet_sizes())),
    ratio="1fr 1.3fr"), kicker="EXTRA READING · 3 MINUTES", page=16, timer=180,
    strat=("CONTROL THE GAME", "Teacher reads with pauses at every number. Students point to the number on the page as it is read.", "Numbers to check they found: 11 Earths wide, 1,300 Earths inside, 0.69 g/cm³ for Saturn, 1.0 for water, over 270 moons."),
    bloom=("APPLY", "Jupiter is 11 Earths wide. Why do about 1,300 Earths fit inside it?", "Width grows in one direction, but volume grows in three: 11 × 11 × 11 is about 1,331.")))

S.append(slide("Do Now · THE PLANET TEST · 2006, three tests, all must pass", cols(
    '<div style="height:100%;display:flex;flex-direction:column;gap:10px"><div style="flex:1;min-height:0">' + planet_test_flow() + '</div>' +
    table(["Object", "Test 1: orbits the Sun?", "Test 2: round?", "Test 3: cleared its path?", "Planet or not?"], [["Earth", "", "", "", ""], ["Jupiter", "", "", "", ""], ["Pluto", "", "", "", ""], ["Ceres", "", "", "", ""], ["the Moon", "", "", "", ""]], cls="small") + '</div>',
    reveal("Reveal the completed test", "<b>Earth:</b> yes, yes, yes → planet. <b>Jupiter:</b> yes, yes, yes → planet. <b>Pluto:</b> yes, yes, <b>no</b> → dwarf planet. <b>Ceres:</b> yes, yes, <b>no</b> → dwarf planet. <b>The Moon:</b> <b>no</b> (it orbits Earth), yes, no → a moon, not a planet.", tag="ANSWER KEY") +
    qa("4. Use the planet test to explain why Pluto was removed in 2006. Which test does it fail?", "Pluto fails Test 3. It orbits the Sun and is round, but it shares its icy neighborhood, the Kuiper Belt, with thousands of other frozen objects, so it has not cleared its path. In 2006 the International Astronomical Union agreed a planet must pass all three tests, so Pluto became a dwarf planet.", num=4),
    ratio="1.5fr 1fr"), kicker="CLASSIFICATION · 6 MINUTES", page=16, timer=360,
    strat=("EVERYBODY WRITES", "Yes or no in every box before discussion. Then Cold Call the Moon row: it is the one students argue about.", "The Moon: orbits the Sun? No, it orbits Earth. Round? Yes. Cleared its path? It is not its own path. Verdict: not a planet, it is a moon. Ceres fails test 3; Pluto fails test 3."),
    bloom=("APPLY", "Apply the three tests to Ganymede, which is bigger than Mercury. Planet or not?", "Not a planet. It fails Test 1: it orbits Jupiter, not the Sun. So it is a moon, however big it is.")))

# p17
S.append(slide("Pluto on trial", cols(
    viewport(pluto_scale()) ,
    dyk("Pluto is smaller than our Moon", "Pluto is only 2,377 km across, about two thirds the width of our Moon. It shares its icy neighborhood, the Kuiper Belt, with thousands of other frozen objects, which is why it fails Test 3. Astronomers now call it a dwarf planet, and so is Ceres in the asteroid belt. In 2015 the New Horizons probe flew past and found a giant heart-shaped plain of nitrogen ice. Pluto takes 248 Earth years to orbit the Sun once, so it has not completed a single orbit since it was discovered in 1930.") +
    reading('<p>In 2005 astronomers found Eris, a frozen world beyond Pluto that is almost exactly the same size. If Pluto were a planet, Eris had to be one too, and maybe dozens more. So in 2006 the International Astronomical Union voted on the three tests you just used.</p>', title="EXTRA READING · The world that demoted Pluto", m="INDEPENDENT READING",
            booster="name the test Pluto fails (it has not cleared its orbit) to crack the Knight Check 2 challenge.", challenge="write a headline of no more than six words for this reading in the margin.", grow=False),
    ratio="1fr 1.1fr"), kicker="FACT BREAK · EXTRA READING · 4 MINUTES", page=17, timer=240,
    strat=("INDEPENDENT READING", "Silent. Then Cold Call: 'Why did finding Eris force astronomers to write a rule?'", "Eris is about Pluto's size, round, and orbits the Sun. If Pluto was a planet, Eris had to be one too, and possibly dozens more. Astronomers needed a rule to decide, so in 2006 they wrote the three tests."),
    bloom=("UNDERSTAND", "If Pluto were a planet, why would Eris have to be one too?", "Eris is almost the same size, round, and orbits the Sun. Any rule that lets Pluto in lets Eris in, and maybe dozens more Kuiper Belt worlds.")))

S.append(slide("Pluto on trial · the graphic organizer", cols(
    qa("THE CASE FOR PLUTO (it should be a planet because…)", "It orbits the Sun; its own gravity made it round; it has five moons and an atmosphere; it was called a planet for 76 years; New Horizons found mountains, glaciers and a heart-shaped plain, so it is a real world.") +
    qa("THE CASE FOR THE IAU (it should NOT be a planet because…)", "It has not cleared its orbit: it shares the Kuiper Belt with thousands of frozen objects. It is smaller than our Moon. Eris is the same size, so keeping Pluto would mean dozens of new 'planets'. A rule must apply to everyone."),
    qa("MY VERDICT (planet / dwarf planet) and the ONE test that decided it", "Dwarf planet. Test 3 decided it: a planet must have cleared its path, and Pluto has not. A student who argues 'planet' with evidence still earns the Knight if the reasoning is honest.") +
    dyk("Pluto has a heart", "New Horizons photographed a bright, heart-shaped plain on Pluto, now called Tombaugh Regio after Clyde Tombaugh, who discovered Pluto in 1930. The western half of the heart is a basin of nitrogen ice that slowly churns like a lava lamp. Pluto also has five moons, and its biggest, Charon, is so large that the two circle a point in the space between them.") +
    card("Be ready to defend your verdict in the Six Hats board later in this lesson.", cls="sand", title="KEEP IT")),
    kicker="GRAPHIC ORGANIZER · EVIDENCE THEN VERDICT · 5 MINUTES", page=17, timer=300,
    strat=("TURN AND TALK", "Partners take opposite sides for 90 seconds each, then write the verdict together.", "Verdict: dwarf planet. For: round, orbits the Sun, has moons. Against: shares the Kuiper Belt with thousands of objects, so it fails test 3, and Eris is just as big."),
    bloom=("EVALUATE", "Which single test settles Pluto's case?", "Test 3, clearing its path. Pluto shares the Kuiper Belt with thousands of other icy objects, so it is a dwarf planet.")))

# p18 · Venn as drag-to-zone
S.append(slide("Do Now · VENN · Inner, outer, or true of ALL eight?",
    drop_zones([("rocky", "inner"), ("mainly gas", "outer"), ("small", "inner"), ("giant", "outer"), ("has rings", "outer"), ("solid surface", "inner"), ("orbits the Sun", "both"), ("roughly spherical", "both"),
                ("held by gravity", "both"), ("closer to the Sun", "inner"), ("solid core deep inside", "both"), ("you could stand on it", "inner"), ("many moons", "outer"), ("short year", "inner"), ("long year", "outer"), ("farther from the Sun", "outer")],
               [("inner", "INNER planets only"), ("both", "BOTH · true of all eight"), ("outer", "OUTER planets only")]),
    kicker="SORT · THE CENTRE IS ONLY FOR WHAT IS TRUE OF ALL EIGHT · 5 MINUTES", page=18, timer=300,
    strat=("NO OPT OUT", "Students sort on paper first. Then one student drags at the board while the class calls 'inner, outer, both'. 'Solid core deep inside: which zone, and why?'", "Both. The giants have cores too, buried thousands of kilometres down. Inner-only: rocky surface, small, few or no moons, close to the Sun. Outer-only: rings, many moons, mostly gas or ice, huge."),
    bloom=("ANALYZE", "Which word is the trickiest to place, and why?", "'Solid core deep inside' belongs in BOTH: the giants have cores too, buried thousands of kilometres down. Another BOTH idea: all eight are held by the Sun's gravity."),
    notes="Drag each word into a zone. Check marks green and red; Show the answer sorts them all. BOTH-zone extras students suggest: they all spin on an axis; they all formed 4.5 billion years ago from the same cloud."))

# p19 · Six hats
S.append(slide("Thinking routine · Six Thinking Hats · The Mission Selection Board", cols(
    card("Your group of six is the Mission Selection Board. The agency can afford ONE new robotic mission. Read the four Mission Fact Cards (Venus, Mars, Europa, Neptune). Decide: which target gets the mission? Every member wears a different hat. The Blue Hat leads and reports.", cls="ink", title="YOUR MISSION") +
    card(ul(["One voice at a time.", "Build on the last speaker.", "Disagree with the idea, never the person."]), title="SPEAKING AND LISTENING RULES"),
    '<div class="two">' + "".join(f'<div class="card" style="display:flex;gap:10px;align-items:center;margin:0">{hat_icon(c, 52)}<div><b>{n}</b><div class="small">{d}</div></div></div>' for n, c, d in [
        ("White · Facts & information", "#F2F2F2", "What data do we have, what is missing, where could we get it? Facts only."),
        ("Red · Feelings & intuition", "#D7263D", "Gut reactions and hunches. No need to justify."),
        ("Black · Caution & risk", "#13203A", "Weaknesses, what could go wrong, what it would cost."),
        ("Yellow · Benefits & value", "#F2C94C", "Advantages, discoveries, positive outcomes if it works."),
        ("Green · Creativity & alternatives", "#2E9E5B", "A different target, another way, a smarter plan."),
        ("Blue · Process & control", "#2B6FD6", "Sets the agenda, gives each hat its turn, keeps time, sums up.")]) + '</div>',
    ratio="1fr 1.3fr"), kicker="TEAM SCIENCE · GROUPS OF SIX · ASSIGN HATS · 2 MINUTES", page=19, timer=120,
    strat=("TEAM SCIENCE", "Assign hats in two minutes. Then the fact cards slide for the discussion, then the Board Notes slide for the vote.", "Six roles per board: White facts, Red feelings, Black risks, Yellow benefits, Green new ideas, Blue chair. Nobody speaks out of hat."),
    bloom=("EVALUATE", "Why look at one decision through six different hats?", "So no single way of thinking takes over. Facts, feelings, risks, benefits and new ideas each get a turn, and the Blue Hat keeps them in order.")))

S.append(slide("Evidence · The four mission fact cards", '<div class="two" style="height:100%">' +
    card(f'<div style="display:flex;gap:10px;align-items:center">{mission_icon("Venus")}<b style="font-size:20px">VENUS</b></div>' + ul(["Surface temperature: 465 °C, the hottest planet", "Year length: 0.62 Earth years", "A probe must survive crushing pressure and acid clouds", "Almost Earth's twin in size (0.95 × Earth's diameter)", "Spins backward, so the Sun rises in the west, and one day lasts longer than its year"], cls="small"), cls="sand") +
    card(f'<div style="display:flex;gap:10px;align-items:center">{mission_icon("Mars")}<b style="font-size:20px">MARS</b></div>' + ul(["Frozen water confirmed underground", "Day length: 24.6 hours, almost like ours", "Year length: 1.88 Earth years", "Rovers already there: landing is proven", "Olympus Mons, its giant volcano, is about two and a half times the height of Everest"], cls="small")) +
    card(f'<div style="display:flex;gap:10px;align-items:center">{mission_icon("Europa")}<b style="font-size:20px">JUPITER\'S MOON EUROPA</b></div>' + ul(["A salty ocean may hide under the ice", "Best chance of finding life beyond Earth", "Travel time: about 6 years", "Radiation could damage the probe", "Slightly smaller than our Moon, with an ice crust that cracks and shifts like sea ice"], cls="small")) +
    card(f'<div style="display:flex;gap:10px;align-items:center">{mission_icon("Neptune")}<b style="font-size:20px">NEPTUNE</b></div>' + ul(["Visited only ONCE, in 1989", "Winds up to 2,100 km/h, the fastest known", "Travel time: about 12 years", "Year length: 164.8 Earth years", "Its big moon Triton orbits backward and may be a captured dwarf planet"], cls="small"), cls="sand") + '</div>',
    kicker="EVERY HAT USES THESE CARDS · 8 MINUTES OF DISCUSSION", page=19, timer=480,
    strat=("TEAM SCIENCE", "Blue Hat runs the order: White, Yellow, Black, Red, Green, then Blue sums up. Teacher circulates with a clipboard listening for numbers.", "Listen for numbers from the cards: 465 °C, 6 years, 12 years, 2,100 km/h, 15 to 25 km of ice. A board that argues without a number has skipped the White Hat."),
    bloom=("ANALYZE", "Compare the four cards: which numbers show the biggest difference between these worlds?", "Temperature and travel time. Venus is 465 °C and close; Neptune is freezing and 12 years away. The numbers on the cards are the inner-versus-outer difference made real.")))

S.append(slide("Extra reading · How NASA really chooses", cols(
    reading('<p>Every ten years, hundreds of planetary scientists write a giant report called the Decadal Survey, ranking the biggest unanswered questions about our Solar System. In 2022 their top choice for the next large mission was a Uranus Orbiter and Probe. Why? No spacecraft has visited Uranus since Voyager 2 flew past in 1986, getting only a few hours of close-up views. The scientists argued much like your board: what could we discover (Yellow Hat), what could go wrong (Black Hat), and what do the facts say (White Hat). A trip to the outer planets takes many years, and a large mission costs billions of dollars, so the choice really matters.</p>',
            title="EXTRA READING · How NASA really chooses", m="READ IN PAIRS", booster="use one real risk (distance, cold, travel time, radiation) in your EVALUATE answer to show Black Knight thinking.", challenge="draw a tiny sketch in the margin that sums up the big idea."),
    qa("Why would scientists pick Uranus over Mars, which is easier to reach?", "Mars has been visited by many rovers; Uranus has had only a few hours of close-up views in 1986. The Decadal Survey ranks unanswered questions, and Uranus has the biggest gap in our knowledge.") +
    qa("Which hat was the Decadal Survey wearing when it worried about travel time and cost?", "The Black Hat: caution and risk management.") +
    card("Read this while the boards are still arguing: it gives the Black Hat and the Yellow Hat real ammunition.", cls="light", title="WHEN TO USE IT"),
    ratio="1.2fr 1fr"), kicker="EXTRA READING · DURING THE BOARD · 3 MINUTES", page=19, timer=180,
    strat=("READ IN PAIRS", "Alternate sentences. At the end, each partner names one hat the scientists used and the evidence for it.", "White Hat: Uranus visited only once, in 1986. Black Hat: 12-year journey, cost. Yellow Hat: a whole planet system almost unexplored. Blue Hat: the Decadal Survey itself, which ranks all the missions."),
    bloom=("APPLY", "Which hat were the scientists wearing when they worried about travel time and cost?", "The Black Hat: caution and risk. 'No spacecraft has visited Uranus since 1986' is the White Hat; 'what could we discover' is the Yellow Hat.")))

# p20 · board notes + vote
S.append(slide("Board Notes · then the agency votes", cols(
    table(["HAT", "QUICK FACTS AND POINTS THIS HAT RAISED"], [["White · Facts", ""], ["Red · Feelings", ""], ["Black · Caution", ""], ["Yellow · Benefits", ""], ["Green · Creativity", ""], ["Blue · Process", ""]], cls="small") +
    fill("OUR BOARD'S DECISION (Blue Hat writes, everyone signs): We choose ____________ because…") +
    reveal("Reveal a model Board Notes for Europa", "<b>White:</b> 6-year trip; ocean under 15 to 25 km of ice; radiation is high; no lander has been there. <b>Red:</b> excited by the chance of life, nervous about the radiation. <b>Black:</b> radiation could kill the probe; 6 years is a long wait; we cannot land. <b>Yellow:</b> the best chance of finding life beyond Earth; twice Earth's ocean water. <b>Green:</b> fly past many times instead of landing; scan for the safest future landing spot. <b>Blue:</b> vote 5 to 1 for Europa because the discovery would be the biggest and the risk can be managed by flying past."),
    '<div style="height:100%;display:flex;flex-direction:column;gap:8px"><div class="ct">LIVE VOTE · one vote per board · tap +1</div><div style="flex:1;min-height:0">' +
    vote_tally([("Venus", mission_icon("Venus")), ("Mars", mission_icon("Mars")), ("Europa", mission_icon("Europa")), ("Neptune", mission_icon("Neptune"))]) + '</div></div>',
    ratio="1.1fr 1fr"), kicker="ONLY WHEN EVERY ROW IS FILLED DOES THE BOARD VOTE · 5 MINUTES", page=20, timer=300,
    strat=("SHOW CALL", "Project one board's notes. 'Which hat gave the strongest evidence? Read it to us.' Then each Blue Hat announces and the class taps the tally.", "Strongest evidence usually comes from the White Hat (a number from a card) or the Black Hat (a risk that could end the mission). Tally one vote per board."),
    bloom=("EVALUATE", "Did your board reach the same decision as NASA? Does that make it right?", "Not necessarily. A decision is right when it follows the evidence and weighs the risks. Different boards can reach different defensible answers from the same facts.")))

S.append(slide("This month in space · the real board chose Europa", cols(
    viewport(clipper_route()),
    dyk("The real board chose Europa", "NASA's Europa Clipper launched on October 14, 2024 and arrives at Jupiter in 2030. It will fly past Europa about 49 times, scanning the ice for the hidden ocean. The mission cost about 5 billion dollars, which is why real agencies debate exactly as you just did. Europa's hidden ocean may hold twice as much water as all of Earth's oceans combined, under an ice shell perhaps 15 to 25 km thick. Clipper will not land: it will scan the ice from above, searching for the safest spot where a future lander could one day drill.") +
    qa("On 3 December 2026 Clipper flew PAST EARTH, two years after it launched from Earth. Why come back?", "A gravity assist. Flying close past a planet lets a spacecraft borrow some of the planet's speed for free. Clipper swung past Mars in 2025 and Earth on 3 December 2026 to pick up the speed it needs to reach Jupiter in 2030. Earth gave it a push and barely noticed.") +
    card("Clipper reaches Jupiter in April 2030, when you are in Grade 8. The ocean question will be answered while you are still at school.", cls="ink", title="HOOK"),
    ratio="1.4fr 1fr"), kicker="FUN INTERVAL · 2 MINUTES · REAL NEWS, DECEMBER 2026", page=20, timer=120,
    strat=("TURN AND TALK", "'Did your board pick Europa? If not, what did NASA see that you did not?' 45 seconds, then Cold Call.", "NASA weighed the chance of finding life against the risks and chose Europa Clipper; a board that chose differently is not wrong if its evidence was real. NASA's extra factor: a mission already designed, funded and launched in 2024."),
    bloom=("ANALYZE", "Why fly past Earth on the way to Jupiter?", "A gravity assist. Passing close to a planet lets the spacecraft borrow some of its speed for free, saving years of travel and tonnes of fuel."),
    notes="Sources: NASA Europa Clipper mission pages; Earth gravity-assist flyby 3 December 2026 (NASA, Harvard CfA Current Night Sky, December 2026). Update yearly."))

S.append(film_slide("Europa Clipper · NASA mission trailer", "AOEtSq7XHA8", "2 min",
    "Spot every hat as you watch: one Yellow Hat benefit, one Black Hat risk, one White Hat number. Write them on your whiteboard for the Turn and Talk.",
    ("EVALUATE", "Did NASA choose for the same reasons your board did? Name one reason that matched and one that did not."),
    page=20, links=[("Gas Giants Weather · Crash Course Kids 43.2 (storms, winds, methane rain on the outer planets · 4:43)", "https://www.youtube.com/watch?v=WoPtsnIcSv8"), ("Cassini's first dive between Saturn and its rings · NASA JPL", "https://www.youtube.com/watch?v=iKp9eDcknus")],
    notes="Play straight after the vote so the class compares its decision with the real one."))

S.append(slide("Europa, cut open · what Clipper is looking for", cols(
    viewport(europa_cutaway()),
    qa("Why can Clipper not simply land and drill?", "The ice shell may be 15 to 25 km thick, no drill has ever gone that deep off Earth, and Jupiter's radiation would damage a lander that stayed. Flying past 49 times keeps the spacecraft safer and maps the whole moon.") +
    qa("Why would a salty ocean matter?", "Every place on Earth with liquid water has life. A warm, salty ocean under the ice is the best chance of finding life beyond Earth, which is why the Yellow Hat wins the argument.") +
    qa("Which inner-vs-outer fact makes Europa possible?", "Europa orbits Jupiter, an outer giant 778 million km from the Sun, so it is cold enough to keep a thick ice shell over its ocean. An inner planet like Venus (465 °C) is far too hot for liquid water."),
    ratio="1.3fr 1fr"), kicker="KEY DIAGRAM · 3 MINUTES", page=20, timer=180,
    strat=("COLD CALL", "'Finger on the ocean. Finger on the ice. How thick? How many flybys?'", "Ice shell 15 to 25 km thick; salty ocean beneath, possibly twice Earth's water; 49 flybys, no landing."),
    bloom=("UNDERSTAND", "Using the cutaway, explain the Clipper mission in one sentence.", "Clipper will fly past Europa 49 times to scan the 15 to 25 km ice shell and find out whether the salty ocean beneath it could support life.")))

# p21
S.append(slide("Choose your chili", '<div class="chili">' +
    f'<div class="lvl g"><div class="lvl-h">{chili_icon("#2E9E5B")}</div>Under your decision, list one fact each hat contributed.{reveal("Model answer", "White: Europa is a 6-year trip. Red: the idea of alien life excites us. Black: radiation could damage the probe. Yellow: the best chance of finding life beyond Earth. Green: fly past 49 times instead of landing. Blue: we voted 5 to 1 after every hat spoke.")}</div>' +
    f'<div class="lvl o"><div class="lvl-h">{chili_icon("#F28C28")}</div>Write the losing planets a polite one-sentence rejection letter that uses real data.{reveal("Model answer", "Dear Venus, with a surface of 465 °C and crushing acid clouds our probe would not survive long enough to repay 5 billion dollars, so this year the mission goes to Europa. Dear Neptune, a 12-year journey is twice Europa\'s, so we must wait. Dear Mars, rovers are already there, and we want a question nobody has answered yet.")}</div>' +
    f'<div class="lvl r"><div class="lvl-h">{chili_icon("#D7263D")}</div>Your budget doubles: plan a SECOND mission that answers a different question than the first.{reveal("Model answer", "Mission 2 goes to Neptune, the planet visited only once, in 1989. Question: why does Triton orbit backward, and is it a captured dwarf planet? Plan: an orbiter that arrives after 12 years, measures the 2,100 km/h winds and photographs Triton on every pass. It answers a question about the outer family that Europa cannot.")}</div></div>',
    kicker="DIFFERENTIATED TASK · TICK YOUR LEVEL · 6 MINUTES", page=21, timer=360,
    strat=("RIGHT IS RIGHT", "'Real data' means a number from a fact card. A letter without a number is not finished.", "Green: one number, e.g. 'Venus is 465 °C.' Orange: two. Red: a new question with its own numbers, e.g. 'Mars has frozen water underground; how deep?'"),
    bloom=("CREATE", "Red chili: why must your second mission ask a different question?", "Because a mission is built to answer one question. A new question, such as 'how deep is Mars's frozen water?', needs a different target and different instruments.")))

S.append(slide("Think deeper · EVALUATE", cols(
    card(big("Was your board's mission choice the best one? Judge it using one inner-vs-outer planet fact and one risk the Black Hat raised."), cls="ink") +
    card("A judgment needs three parts: the verdict, the fact, the risk. Then say why the fact outweighs the risk, or does not.", cls="sand", title="HOW TO EARN THE BLACK KNIGHT"),
    card('<div class="small" style="margin-bottom:6px"><b>VERDICT</b> &nbsp;Our choice of ________ was / was not the best one.</div><div class="small" style="margin-bottom:6px"><b>FACT (inner vs outer)</b> &nbsp;________ is an inner / outer planet, so ________.</div><div class="small" style="margin-bottom:6px"><b>RISK (Black Hat)</b> &nbsp;The biggest danger is ________.</div><div class="small"><b>WEIGH IT</b> &nbsp;The fact outweighs the risk because ________.</div>', cls="light", title="SENTENCE FRAME · FOUR MOVES") +
    qa("Reveal a Black Knight answer", "Our choice of Europa was the best one, but not a safe one. Inner-vs-outer fact: Europa orbits Jupiter, an outer gas giant 778 million km from the Sun, so it is cold enough to keep a thick ice shell over its ocean, which is exactly what makes it interesting; an inner planet like Venus is too hot (465 °C) for liquid water. Risk the Black Hat raised: Jupiter's radiation could damage the probe during the six-year mission. Judgment: the risk is real, but it can be managed by flying past 49 times rather than staying close to Jupiter, so the possible discovery of life outweighs it.")),
    kicker="HIGHER-ORDER CHALLENGE · AFTER THE CHILI · 4 MINUTES", page=21, timer=240,
    strat=("STRETCH IT", "When a student says 'because it is interesting', ask: 'Which fact? Which risk? Would the Black Hat agree?'", "A complete answer names a fact with a number, a risk, and why the fact outweighs the risk. 'Interesting' on its own is a Red Hat answer."),
    bloom=("EVALUATE", "What is your verdict, and which fact and which risk back it up?", "Model: Europa, because it is an outer-planet moon cold enough to keep an ocean under ice (fact), and the risk of Jupiter's radiation is managed by flying past rather than staying in orbit.")))

# p22 · Knight Check with drag sort
S.append(slide("Knight Check · Lesson 2 · Standard 1, part 2 of 2", cols(
    '<div style="height:100%;display:flex;flex-direction:column;gap:8px"><div class="ct">1. THE TWO FAMILIES · drag each planet home, in order from the Sun</div><div style="flex:1;min-height:0">' +
    drop_zones([(n, "inner" if i < 4 else "outer") for i, n in enumerate(["Jupiter", "Mercury", "Neptune", "Venus", "Saturn", "Earth", "Uranus", "Mars"])] if False else
               [("Jupiter", "outer"), ("Mercury", "inner"), ("Neptune", "outer"), ("Venus", "inner"), ("Saturn", "outer"), ("Earth", "inner"), ("Uranus", "outer"), ("Mars", "inner")],
               [("inner", "INNER (terrestrial): small, rocky, a surface to stand on"), ("outer", "OUTER (giants): gas and ice, rings, no surface")], cols_=2) + '</div></div>',
    qa("2. Saturn's rings look solid from Earth. What are they really? Use 'particles'.", "Billions of separate particles of ice and rock, each orbiting Saturn at its own distance like a tiny moon. From far away the particles blur into what looks like a solid disc.", num=2) +
    qa("3. Compare Mars and Jupiter: TWO inner-vs-outer differences, each backed by a number.", "Size: Mars is 6.8 thousand km across while Jupiter is 139.8, about 20 times wider. Year length: Mars orbits in 1.88 Earth years, Jupiter in 11.86, because Jupiter is 778.5 million km from the Sun, more than three times Mars's 227.9.", num=3) +
    qa("4. ★ CHALLENGE: Pluto used to be the ninth planet. Why does it fit neither family?", "Not inner: it is far beyond Neptune in the frozen Kuiper Belt, not close to the Sun. Not outer: it is tiny (2,377 km, smaller than our Moon) and made of rock and ice, not a gas giant. And it fails Test 3 of the planet test, so it is a dwarf planet in a third group.", num=4),
    ratio="1.1fr 1fr"), kicker="ASSESSMENT · 10 MINUTES", page=22, timer=600,
    strat=("NO OPT OUT", "Books closed. Blue Knight: 2 science words in context and 1 piece of evidence. Black: 3 words, 2 pieces of evidence, the why.", "Science words: terrestrial, gas giant, ice giant, dwarf planet, orbit, cleared its path. Evidence: Pluto shares the Kuiper Belt; Jupiter has no surface. The why: a planet must orbit the Sun, be round and clear its path."),
    notes="Rubric page 3. The drag sort is for marking together afterwards: students write the families on page 22 first."))

# p23-24 poster
S.append(slide("Knight Check · 5 · Mini poster · Visit an Outer Planet", cols(
    checklist(["A labeled sketch of ONE outer planet", "Three TRUE facts, at least one with a number", "One honest warning for tourists (why can't they land?)", "Accurate science: that earns the knight, not coloring"], lead="SUCCESS CHECKLIST · pull-out leaf, pages 23 to 24") +
    card("Plan on side 1 (planet, title, three facts, warning, sources, rough layout). Final poster on side 2: title at the top, sketch in the middle, facts along the bottom.", cls="sand", title="PLAN FIRST, THEN POSTER") +
    qa("A model plan: Saturn", "Title: 'Saturn: the planet that floats'. Fact 1: 116.5 thousand km wide, nine Earths. Fact 2: its rings are billions of ice and rock particles, mostly 10 m thick. Fact 3: density 0.69 g/cm³, it would float in water. Warning: there is no surface to land on; you would sink into gas and be crushed. Sources: pages 13, 15, 16."),
    viewport(rings_zoom(pre="r2")), ratio="1fr 1.2fr"),
    kicker="ASSESSMENT · POSTER · FINISH AT HOME", page=23,
    strat=("SHOW CALL", "Project one plan: 'Which fact has a number? Is the warning honest science?'", "An honest warning states a real risk: radiation at Jupiter, 465 °C on Venus, a 12-year journey. A warning with no fact behind it is decoration."),
    bloom=("CREATE", "What makes a poster teach at a glance?", "One big idea, one striking image, three true facts with at least one number, and nothing that is not needed.")))

# p25-26 Teach-It
S.append(slide("Homework · Teach-It Project · Solar System Showcase", cols(
    card("A project made to TEACH another student ONE true idea about the Solar System. Choose a format, decide who you will teach, plan it on the pull-out leaf (pages 25 to 26), then try it on one person.", cls="ink", title="THE BRIEF") +
    '<div class="two">' + "".join(card(f"<b>{t}</b><br><span class='small'>{d}</span>", cls="") for t, d in [("DIORAMA", "A shoebox scene, labeled, with a scale note."), ("POSTER", "One big idea, one striking image, three true facts with numbers."), ("INFOGRAPHIC", "Numbers turned into pictures; every number needs a source."), ("FACT FILE", "A mini dossier on one world with one open question."), ("3D MODEL", "A hanging planet, an orrery or a to-scale set, with a scale card."), ("YOUR OWN IDEA", "Comic, brochure, podcast script, stop-motion. Check with your teacher.")]) + '</div>',
    reading('<p>Scientists who study learning have found something useful: students who prepare to teach an idea to someone else remember it better than students who only study it for a test. Researchers call this the protege effect. Explaining forces you to put the idea in order, choose simple words and notice the parts you do not understand yet. So this project is not only a gift to the student you teach. It is the best revision you will do all unit.</p>',
            title="EXTRA READING · Teaching is the strongest way to learn", m="READ ALOUD", booster="when you plan, write down the ONE question your learner should be able to answer at the end.", challenge="box the sentence that explains WHY teaching helps you learn, and tell a partner in your own words.", grow=False) +
    qa("Why does preparing to teach beat studying for a test?", "Because explaining forces you to put the idea in order, choose simple words and notice what you do not understand yet. The protege effect."),
    ratio="1fr 1.1fr"), kicker="TAKE-HOME PROJECT · DUE DATE ON THE SHEET", page=25,
    strat=("COLD CALL", "'Who will you teach, and what is the ONE question they will answer at the end?' Three students, three different formats.", "Model: 'I will teach my brother. At the end he will answer: why is Pluto not a planet?' A good question has one clear answer the audience could not give before."),
    bloom=("CREATE", "Why does preparing to teach beat studying for a test?", "The protégé effect: to teach, you must put ideas in order, use simple words and notice the gaps in your own understanding.")))

S.append(slide("Exit game · Knight round · whiteboards up on three",
    quiz_block([["Name the four terrestrial planets in order.", "Mercury, Venus, Earth, Mars."], ["Gas giants or ice giants: Uranus and Neptune?", "Ice giants: rich in frozen water, ammonia and methane."], ["What are Saturn's rings made of?", "Billions of separate particles of ice and rock."],
                ["Which planet test does Pluto fail?", "Test 3: it has not cleared its path around the Sun."], ["How many Earths fit across Jupiter?", "About 11."], ["Which hat asks 'what could go wrong'?", "The Black Hat: caution and risk management."]]),
    kicker="PLENARY · 3 MINUTES · BACK TO THE SUCCESS CRITERIA",
    strat=("COLD CALL + WHITEBOARDS", "Start, read the question, boards up on three. Tap the table that was first AND right. Six questions, one class score, one badge.", "Answers appear on screen after each 20-second round. Tap the table button only when the board is right; a fast wrong answer scores nothing."),
    bloom=("REMEMBER", "Six quick checks: what are today's core facts?", "Inner planets are small and rocky; outer planets are giants of gas or ice with rings. The families split at the asteroid belt. A planet must orbit the Sun, be round and clear its path. Pluto is a dwarf planet. Europa Clipper reaches Jupiter in 2030.")))

doc = build(N, TITLE, "\n".join(S), theme="astronomy")
size = write("/home/claude/ppp/out/Planets_Pulls_Power_Lesson_2_Slideshow.html", doc)
print("L2 v2", len(S), "slides", round(size/1e6, 2), "MB")
