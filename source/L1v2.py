from frame2 import *
from diagrams import *

N = 1; TITLE = "Welcome to the Solar System"
LO = "Name and order the eight planets; describe what else orbits the Sun (moons, asteroids, comets); explain why the Sun matters more than everything else combined; build a scale model and feel how empty space really is."
STD = "Identifies major Solar System objects and distinguishes between inner and outer planets"

S = []
LO_SHORT = "Name the eight planets in order and explain what else orbits the Sun."
S.append(title_slide(N, TITLE, LO_SHORT, STD, hero=hero_orbits()))
S.append(gameplan_slide([("Word search", 4), ("Words, goals", 4), ("The diagram", 6), ("Front door", 3), ("KWL", 3), ("Be the Solar System", 6),
                         ("Reading + film", 11), ("Zoom In", 5), ("Data table", 8), ("Mnemonic", 3), ("Chili + Think Deeper", 12), ("Peppercorn Walk", 15), ("Knight Check", 10)], 90,
                        trim="For 60 minutes: Peppercorn Walk to 10 minutes, Think Deeper as homework, and the 'To Scale' film saved for next lesson's starter."))

# p5 · While you wait
S.append(slide("While you wait · Space word search", cols(
    wordsearch_block(["G C A S N H H B S L", "I B E P I X R P U W", "X N A H C M D L N B", "K D X K S O N A Q I", "O A A N T O D N R B", "X R I I A N Q E X I", "V Z B T R Y H T R D", "Z P S I H C O M E T", "R U M Q T R F W Z V", "A L J W H M O L L R"],
                     ["PLANET", "ORBIT", "SUN", "MOON", "STAR", "COMET"]),
    card("<b>Find:</b> PLANET · ORBIT · SUN · MOON · STAR · COMET", title="YOUR JOB") +
    card("Start the moment you sit down. No need to wait for anyone else. Circle each word, then write one sentence using two of them.", cls="sand") +
    card("Words run across, down and diagonally. Two of the six run diagonally.", cls="light", title="HINT · ONLY IF STUCK") +
    card(big("This lesson's question: what is actually out there, and how much of it is empty?"), cls="ink"), ratio="1.05fr 1fr"),
    kicker="DO NOW · SILENT START · 4 MINUTES", page=5, timer=240,
    strat=("THRESHOLD", "Greet at the door, point to the screen: 'Pens moving before you sit.' Narrate the positive: 'Three tables already circling.'"),
    notes="Press the orange button (or A) to circle all six words on the grid. Silent start trains the room: everyone busy before the lesson formally begins."))

# p5 · vocabulary and goals
S.append(vocab_slide(N, [
    ("Solar System", "One star, the Sun, together with everything that orbits it.", vocab_icon("solar")),
    ("orbit", "The roughly circular path an object takes around a larger object. Gravity holds every orbit in place.", vocab_icon("orbit")),
    ("planet", "A large, round world that orbits the Sun and has cleared its path. There are eight.", vocab_icon("planet")),
    ("moon (satellite)", "A world that orbits a planet, not the Sun directly. Earth has one; Jupiter has more than ninety.", vocab_icon("moon")),
    ("asteroid belt", "A ring of millions of rocky objects between Mars and Jupiter, too small to be planets.", vocab_icon("belt")),
    ("comet", "A mountain-sized ball of ice and dust on a long, stretched orbit. Near the Sun it grows a tail.", vocab_icon("comet")),
    ("scale model", "A model where every size or distance is shrunk by the same amount, so the proportions stay true.", vocab_icon("scale")),
    ("inner planets", "Mercury, Venus, Earth, Mars: small, rocky, close to the Sun.", vocab_icon("inner")),
    ("outer planets", "Jupiter, Saturn, Uranus, Neptune: giants, far apart, beyond the asteroid belt.", vocab_icon("outer")),
], page=5, bloom=("REMEMBER", "Which word here did you already use in Matter Matters, and what did it mean there?", "Model. In Matter Matters we used the particle model: a simplified version of something real that helps us think. A scale model is the same idea, with every size shrunk by the same amount.")))
S.append(goals_slide(N, LO_SHORT, [
    "name all eight planets in order from the Sun, using a mnemonic I invented",
    "explain what moons, asteroids and comets are, and what each one orbits",
    "say why the Sun is more than 99% of the Solar System, with a number",
    "read the planet data table and round year lengths to whole Earth years",
    "walk the Peppercorn model and explain why 'space is mostly space'",
], page=5))

# p5 · the diagram
S.append(slide("Our Solar System · read the diagram like a scientist", cols(
    viewport(solar_system_orbits()),
    qa("Look first: what sits at the centre, and how many dashed paths circle it?", "The Sun sits at the centre. Eight dashed paths: one orbit for each planet. The dotted ring between the fourth and fifth is the asteroid belt, not an orbit.") +
    qa("Read the callouts: what do they say about the two groups of planets?", "Inner planets: small, rocky, close together. Outer planets: giants, far apart. The asteroid belt sits between the two groups.") +
    qa("Read the small print: what is to scale here, and what is not?", "Planet sizes are to scale with each other; distances are compressed. A scientist's diagram always says what it has shrunk or stretched. At this size Neptune would really be 6 metres away.") +
    card("Watch the planets move: Mercury laps the Sun many times while Neptune barely crawls. That pattern is the Think Deeper question later.", cls="sand", title="LOOK CLOSELY") +
    card('<div class="ct">LAUNCH THE PHOTON · 8 MIN 20 S</div>A dot of light leaves the Sun now and arrives at Earth in 8 minutes 20 seconds, whatever slide we are on. <button class="reveal" onclick="startPhoton()">Launch (P)</button>', cls="light"),
    ratio="1.45fr 1fr"), kicker="KEY DIAGRAM · ANIMATED · 6 MINUTES", page=5, timer=360,
    strat=("COLD CALL", "'Diogo, point to the fourth path out from the Sun. Which planet is on it?' 'Ana, read me the callout about the inner planets.' No hands.", "Fourth path out: Mars. The callout: the four inner planets are small and rocky and sit close to the Sun."),
    bloom=("UNDERSTAND", "Why does this diagram need a 'not to scale' note?", "The planets are drawn to scale with each other, but the distances are squashed. At true scale Neptune's orbit would be 30 times wider than Earth's, and the inner planets would be invisible dots beside the Sun."),
    notes="Press P (or the button) to launch the photon. A small bar in the footer tracks it across every slide; a chime and a banner mark its arrival 8 min 20 s later. Say: 'the light that left the Sun when we started has just reached us.'"))

S.append(slide("The same eight planets · sizes to scale", stack(
    viewport(planet_sizes()),
    cols(qa("Use the labels: how many Earths fit across Jupiter?", "About 11. The labels say Jupiter is 139.8 thousand km wide and Earth 12.8: 139.8 ÷ 12.8 ≈ 10.9."),
    qa("Use the labels: which two planets are near twins?", "Uranus (50.7) and Neptune (49.2). Venus (12.1) and Earth (12.8) are a second pair."),
    qa("The Sun's edge is drawn at the left with its width. Why can't the whole Sun fit on this screen?", "The label says 1,392 thousand km across, ten times wider than Jupiter. At this scale it would be 3 metres wide: wider than the classroom screen.")),
    grow=0), kicker="KEY DIAGRAM · SIZES ONLY · 3 MINUTES", page=5, timer=180,
    strat=("TURN AND TALK", "'Two families jump out of this picture. Name them and the one thing that separates them.' 60 seconds, then Cold Call.", "Inner (Mercury, Venus, Earth, Mars) and outer (Jupiter, Saturn, Uranus, Neptune). What separates them in this picture is size: the inner four are small, the outer four are giants."),
    bloom=("ANALYZE", "Looking only at size, what separates the inner planets from the outer ones?", "All four inner planets are small, under 13 thousand km wide. All four outer planets are giants, 49 to 140 thousand km. Size alone sorts the two families, but it does not tell you what they are made of.")))

S.append(slide("Extra reading · If the Sun were a front door", stack(
    cols(reading("<p>Shrink the Sun to the height of a door (2 m) and Earth becomes a 2 cm grape about 215 m away, the length of two soccer fields. Neptune would be 6.5 km away.</p>",
            title="EXTRA READING · If the Sun were a front door", m="READ ALOUD", booster="use this scale when you build your scale model.",
            challenge="underline the three most interesting facts, then star the one you will still remember next week.", grow=False),
    qa("A grape 215 m from a door. What is this reading really about?", "Emptiness. Even with a door-sized Sun, Earth is two football pitches away and Neptune is across town. Almost all of the Solar System is empty space."), ratio="1.3fr 1fr"),
    viewport(distance_bar()), share=46),
    kicker="EXTRA READING · 3 MINUTES", page=5, timer=180,
    strat=("CONTROL THE GAME", "Teacher reads; students point to each number on the page as it is read. Then: 'Which number surprised you?'", "Any of the three: a 2 m door, a 2 cm grape 215 m away, Neptune 6.5 km away. Most students pick the 6.5 km."),
    bloom=("APPLY", "At the front-door scale, how far away is Mars?", "About 330 m, roughly three football pitches. Earth at 149.6 million km is 215 m; Mars at 227.9 million km is about 1.5 times farther.")))

# p6 · KWL
S.append(slide("My KWL · The Solar System", cols(
    table(["K · What I KNOW", "W · What I WONDER", "L · What I LEARNED"], [["", "", ""]], cls="kwl") +
    card("Use the diagram to spark ideas: fill K and W now. Come back to L at the end of the unit: scientists always return to their first ideas.", cls="sand"),
    qa("K · model entries a Grade 5 scientist might write", "Eight planets; Earth is third; the Sun is a star; the Moon goes around Earth; Jupiter is the biggest; Saturn has rings.") +
    qa("W · model wonders worth keeping all unit", "Why do the planets stay in their orbits? How empty is space really? Why is Pluto not a planet? How do we know how far away things are?") +
    card("W questions are the fuel for the whole unit. Collect three on the board; Lessons 2, 8 and 11 answer them.", cls="light", title="WHY W MATTERS"),
    ratio="1.2fr 1fr"), kicker="THINKING ROUTINE · KWL · 3 MINUTES", page=6, timer=180,
    strat=("EVERYBODY WRITES", "Two entries in K, two in W, silent. Cold Call: 'Read me your best W.' Write three on the board.", "Any real question counts. Strong W examples: Why is Pluto not a planet? How far is the nearest star? Could we live on another planet? Keep the three on the board to answer by Lesson 14."),
    bloom=("REMEMBER", "What do you already know about the Solar System? Give one fact before you are told anything.", "Any true fact counts: eight planets, the Sun is a star, Earth orbits the Sun once a year, the Moon orbits Earth. Listen for misconceptions to fix later: the Sun is not a planet; Pluto is a dwarf planet.")))

# p6 · Be the Solar System
S.append(slide("Thinking routine · Be the Solar System", cols(
    viewport(be_the_solar_system()),
    card(ul(["Six students link arms as the Sun and turn slowly on the spot.", "One student is Earth: walk counterclockwise around the Sun while spinning counterclockwise yourself.", "One student is the Moon: keep circling Earth as it travels.", "Freeze on your teacher's signal."]), title="YOUR CLASS BECOMES THE MODEL") +
    fill("In our model, one full walk around the Sun was one ________ and one spin on the spot was one ________. The Moon circled Earth about ____ times for every single trip around the Sun.") +
    reveal("Reveal the answers", "One full walk = one <b>year</b>. One spin = one <b>day</b>. The Moon circled Earth about <b>12 to 13</b> times per trip (in the model, as many as your Moon managed; the real answer is about 12.4)."),
    ratio="1.35fr 1fr"), kicker="TEAM SCIENCE · WHOLE CLASS · 6 MINUTES", page=6, timer=360,
    strat=("TEAM SCIENCE", "Share roles, agree, record together. Show Call one team's sentence. Swap Earth and Moon after one lap.", "One walk round the Sun = one year. One spin = one day. The Moon circles Earth about 12 times in one walk (12 months)."),
    bloom=("APPLY", "In our class model, what would 365 spins and one walk around the Sun represent?", "One year. Earth spins once a day and travels round the Sun once a year, so 365 spins happen during one full walk.")))

# p6 · DYK + film
S.append(slide("Did you know? · A moon bigger than a planet", cols(
    viewport(moon_vs_planet()) ,
    dyk("A moon bigger than a planet", "Jupiter has more than 90 known moons. Its largest, Ganymede, is bigger than the planet Mercury. Saturn has even more, over 270, but none as large. Earth has just one Moon, and Mercury and Venus have none at all. Ganymede is about 5,270 km across and even has its own magnetic field, the only moon known to make one. Many of the smaller moons are captured asteroids only a few kilometers wide, which is why the count keeps rising as telescopes improve.") +
    film("CC7OJ7gFLvE", "Juno flies past Ganymede and Jupiter · NASA", "3 min"),
    ratio="1.3fr 1fr"), kicker="FACT BREAK · 3 MINUTES", page=6, timer=180,
    strat=("COLD CALL", "'If Ganymede is bigger than Mercury, why is Mercury a planet and Ganymede a moon?'", "What each one orbits. Mercury orbits the Sun, so it is a planet. Ganymede orbits Jupiter, so it is a moon. Size has nothing to do with it."),
    bloom=("ANALYZE", "Ganymede is bigger than Mercury, yet Mercury is a planet and Ganymede is a moon. What decides?", "What the object orbits. A planet orbits the Sun directly; a moon orbits a planet. Ganymede orbits Jupiter, so it is a moon however big it is."),
    notes="The Juno film is real spacecraft footage, about 3 minutes; play 60 seconds if time is short. Jupiter's moon count was 95 in 2023 and keeps rising."))

# p6-7 · reading
S.append(slide("Read · One Star, Many Worlds (1 of 2)", cols(
    reading('<p>Look up on a clear night. Almost every light you see is a distant sun, burning trillions of kilometers away. But eight of those lights are different. They are our neighbors, and they are traveling with us. Our Solar System is one star, the Sun, together with everything that orbits it. An orbit is the roughly circular path an object takes around a larger object, and it is gravity that holds every orbit in place.</p>'
            '<p>Here is the fact that changes how you see everything else in this unit: the Sun is not just the center of the Solar System. In a way, it IS the Solar System. More than 99% of all the matter in the Solar System sits inside the Sun. All eight planets, more than 400 moons, millions of asteroids, and every comet ever recorded must share the leftover one percent. The Sun is a star, a colossal ball of glowing gas so large that one million Earths could fit inside it, and every ray of light that warms your face began its journey there.</p>',
            title="READ · One Star, Many Worlds", m="INDEPENDENT READING"),
    viewport(sun_share()), ratio="1.15fr 1fr"),
    kicker="KEY READING · PART 1 · 4 MINUTES", page=6, timer=240,
    strat=("INDEPENDENT READING", "Silent, finger under the line. At the end: 'Point to the number that changes how you see the unit.'", "Most point to 99%: the Sun holds more than 99% of the mass. Also accept 'one million Earths' or 'eight planets'."),
    bloom=("UNDERSTAND", "Why can the reading say the Sun 'IS the Solar System'?", "Because the Sun holds more than 99% of all the mass. Everything else, all eight planets and every moon, asteroid and comet, adds up to less than 1%.")))

S.append(slide("Read · One Star, Many Worlds (2 of 2) · Reflection pyramid", cols(
    reading('<p>Eight planets circle this giant. In order from closest to farthest they are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, and Neptune. Between Mars and Jupiter lies the asteroid belt, a ring of millions of rocky objects that orbit the Sun but are far too small to be planets. The largest, Ceres, is about 940 km across, roughly the distance from Lisbon to Barcelona. Moons, also called satellites, play by a different rule: they do not orbit the Sun directly. They orbit planets, which orbit the Sun. Earth has one faithful Moon. Jupiter, the giant, has more than ninety.</p>',
            title="READ · One Star, Many Worlds · part 2", m="INDEPENDENT READING"),
    '<div style="height:150px">' + pyramid() + '</div>' +
    card("Rank the three most interesting facts from this reading. Most interesting at the top (1), second in the middle (2), third at the bottom (3).", cls="sand", title="✎ REFLECTION PYRAMID") +
    reveal("Reveal a model pyramid", "1. The Sun holds more than 99% of all the matter. 2. One million Earths would fit inside the Sun. 3. Ceres, the biggest asteroid, is only as wide as Lisbon to Barcelona."),
    ratio="1.15fr 1fr"), kicker="KEY READING · PART 2 · 4 MINUTES", page=7, timer=240,
    strat=("STOP AND JOT", "Pyramid in silence. Cold Call three students for their number one; 'Why did it beat the other two?'", "Any order with a reason from the reading. Listen for evidence words: 'because the reading says…'. A number one with no reason is not finished."),
    bloom=("EVALUATE", "Which of the five objects is the most interesting, and what is your evidence from the reading?", "Any choice with a reason from the reading counts. Model: comets, because they change, growing a tail only when they come near the Sun and losing it again as they leave.")))

S.append(film_slide("Solar System 101 · National Geographic", "libKVRa01L8", "4 min",
    "Listen for the three kinds of object that orbit the Sun. Catch the one fact the reading did NOT tell you, and write it in your W column.",
    ("ANALYZE", "The film and the reading cover the same objects. Which one explained the asteroid belt better, and why?"),
    page=7, links=[("Spaced Out · Crash Course Kids 25.1", "https://www.youtube.com/watch?v=U9TYRSf3xiQ"), ("NASA Eyes on the Solar System (interactive)", "https://eyes.nasa.gov/apps/solar-system/")],
    notes="The reading in pictures. Four minutes. Pause at the asteroid belt if the class needs the Zoom In warm-up."))

# p7 · Zoom In
S.append(slide("Thinking routine · Zoom In · start from one detail", cols(
    viewport(solar_system_orbits(animate=False)),
    qa("1. Look ONLY at the asteroid belt. What do you notice? What do you think it is made of?", "I notice a ring of thousands of tiny dots between Mars and Jupiter, not one solid band, with gaps. I think it is made of rock and metal: leftover building material from when the planets formed, never gathered into one planet because Jupiter's gravity kept stirring it.", num=1) +
    qa("2. Zoom out to the whole diagram. What new idea do you get about how the Solar System is organized?", "Everything orbits one centre, the Sun. The planets come in two groups separated by the belt: four small rocky ones close in, four giants far out. Order, not chaos.", num=2),
    ratio="1.4fr 1fr"), kicker="EVERYBODY WRITES · 5 MINUTES", page=7, timer=300,
    strat=("EVERYBODY WRITES", "Solo scientist: your own thinking, in your own words. Be ready for a Cold Call. Q1 first, in full sentences.", "Q1 model: The Sun is a star at the centre; eight planets orbit it; moons orbit planets; the asteroid belt lies between Mars and Jupiter; comets grow tails near the Sun."),
    bloom=("ANALYZE", "When you zoom out from one planet to the whole system, what pattern appears?", "Everything orbits the Sun in the same direction on nearly the same flat plane: small rocky worlds close in, giants far out, and the asteroid belt between the two families.")))

S.append(slide("Zoom In · 3 · and Did you know? · You are looking into the past", cols(
    qa("3. What does the diagram make you wonder? Write it as a question that starts with 'Why' or 'How'.", "Why do the planets stay in their orbits instead of flying off? How did the asteroid belt get there? Why are the giants so far from the Sun? (Any honest Why or How question earns the tick: it goes in your W column.)", num=3) +
    dyk("You are looking into the past", "Light takes 8 minutes and 20 seconds to reach us from the Sun, so you always see the Sun as it was 8 minutes ago. Light from Proxima Centauri, the nearest star beyond the Sun, is 4.2 years old when it arrives. Light from the Andromeda galaxy, the farthest thing most people can see without a telescope, left it 2.5 million years ago. So looking far away is the same as looking back in time. The James Webb Space Telescope has caught light that set off more than 13 billion years ago, when the universe was young and the first galaxies were still forming."),
    viewport(light_time()), ratio="1fr 1.3fr"),
    kicker="ZOOM IN · FACT BREAK · 3 MINUTES", page=8, timer=180,
    strat=("TURN AND TALK", "'If the Sun switched off right now, when would we know?' 30 seconds, then Cold Call.", "8 minutes 20 seconds later. Light takes that long to cross 150 million km, so we always see the Sun as it was 8 minutes ago."),
    bloom=("APPLY", "Why is a telescope a time machine?", "Light takes time to travel. Sunlight is 8 minutes old when it reaches you; light from Proxima Centauri left over four years ago. A telescope shows objects as they were when their light left, not as they are now.")))

# p8 · data table
S.append(slide("Do Now · DATA · Complete the two empty columns", cols(
    table(["Planet", "Distance from Sun (million km)", "Diameter (thousand km)", "Year length (Earth years)", "Year rounded (whole years)", "Inner or outer?"],
          [["Mercury", "57.9", "4.9", "0.24", "", ""], ["Venus", "108.2", "12.1", "0.62", "", ""], ["Earth", "149.6", "12.8", "1.00", "", ""], ["Mars", "227.9", "6.8", "1.88", "", ""],
           ["Jupiter", "778.5", "139.8", "11.86", "", ""], ["Saturn", "1,432.0", "116.5", "29.45", "", ""], ["Uranus", "2,867.0", "50.7", "84.02", "", ""], ["Neptune", "4,515.0", "49.2", "164.79", "", ""]]) +
    card("Units sit in the column headings only, never after each number. This is how working scientists record and reason.", cls="sand", title="★ THINK LIKE A REAL SCIENTIST"),
    checklist(["I rounded every year length to the nearest whole Earth year.", "I compared decimals digit by digit, not by guessing.", "I wrote inner or outer for all eight planets."]) +
    reveal("Reveal the answer key", "<b>Rounded years:</b> Mercury 0 · Venus 1 · Earth 1 · Mars 2 · Jupiter 12 · Saturn 29 · Uranus 84 · Neptune 165.<br><b>Inner:</b> Mercury, Venus, Earth, Mars. <b>Outer:</b> Jupiter, Saturn, Uranus, Neptune.<br><b>Rounding traps:</b> 0.24 rounds to 0 (it is less than half a year); 11.86 rounds UP to 12; 164.79 rounds UP to 165.", tag="ANSWER KEY") +
    qa("Which planet has a year shorter than one Earth year but a diameter bigger than Mars?", "Venus: 0.62 years, 12.1 thousand km across (Mars is 6.8)."),
    ratio="1.5fr 1fr"), kicker="SCREEN-FREE WRITTEN WORK · 8 MINUTES", page=8, timer=480,
    strat=("STANDARDIZE THE FORMAT", "Whole numbers only in the rounded column; one word in the last. Scan for '0.24 → 0' before revealing: it is the trap.", "Mercury 0.24 rounds to 0, which is correct but feels wrong; accept 0 and discuss why. Last column: inner for the first four, outer for the last four."),
    bloom=("APPLY", "Which planet's year is closest to ten Earth years, and how do you know?", "Jupiter, at 11.86 years. Read the year column: Mars at 1.88 is far below ten, Saturn at 29.45 is far above, so Jupiter is nearest.")))

# fun interval · this month in space (no page: it sits between the p. 8 tasks)
S.append(slide("This month in space · the planet next door took eight years", cols(
    viewport(bepi_route()),
    card("Mercury is the closest planet to the Sun, only 77 million km from Earth at its nearest. A rocket could cover that in a few months. BepiColombo took <b>eight years and 9.9 billion km</b>. Why?", cls="sand", title="THE PUZZLE") +
    qa("Reveal the answer", "Falling toward the Sun is the problem, not the distance. The Sun's gravity speeds a spacecraft up more and more as it falls inward, so by Mercury it is going far too fast to be caught. There are no brakes in space, so BepiColombo looped past Earth once, Venus twice and Mercury six times, using each planet's gravity to slow down, nine loops round the Sun in all. Reaching the planet next door is harder than reaching Jupiter.") +
    card("Also this month: on 3 December NASA's Europa Clipper swung back past Earth to steal speed for its trip to Jupiter, arriving 2030. You will meet it in Lesson 2.", cls="light", title="AND ONE MORE") +
    card("Where is BepiColombo right now? Search 'BepiColombo' tonight. Science starts in April 2027, during this school year.", cls="ink", title="HOOK"),
    ratio="1.45fr 1fr"), kicker="FUN INTERVAL · 2 MINUTES · REAL NEWS, DECEMBER 2026", timer=120,
    strat=("TURN AND TALK", "'Why can't you just fly straight at Mercury?' 45 seconds, then Cold Call. Do not reveal until three ideas are on the board.", "Falling toward the Sun makes the spacecraft faster and faster; Mercury is small, so its gravity cannot catch a fast spacecraft. It has to brake with planet flybys: nine of them over eight years."),
    bloom=("ANALYZE", "Mercury is close to Earth, so why did BepiColombo need eight years to get there?", "Falling toward the Sun makes a spacecraft speed up, and it must slow down to be captured by tiny Mercury. It used nine planet flybys as brakes: one of Earth, two of Venus and six of Mercury."),
    notes="Sources: ESA and JAXA BepiColombo arrival updates (orbit insertion 21 Nov 2026; MPO and Mio separation 9 to 10 Dec 2026; 9.9 billion km, nine flybys). Europa Clipper Earth flyby 3 Dec 2026. Update this slide each year with the current story."))

# p8 · mnemonic
S.append(slide("Do Now · CREATE · Invent your mnemonic", cols(
    card(mnemonic_chips() + spin_machine() + "<p class='center'>Beat the machine: invent a sentence whose words begin with <b>M, V, E, M, J, S, U, N</b>. The sillier it is, the better you will remember it. Teach it to your partner.</p>", cls="sand") +
    qa("Three model mnemonics (yours should be sillier)", "<b>M</b>y <b>V</b>ery <b>E</b>nergetic <b>M</b>other <b>J</b>ust <b>S</b>erved <b>U</b>s <b>N</b>oodles. · <b>M</b>onkeys <b>V</b>isiting <b>E</b>arth <b>M</b>ight <b>J</b>uggle <b>S</b>even <b>U</b>mbrellas <b>N</b>ightly. · <b>M</b>r <b>V</b>olcano <b>E</b>ats <b>M</b>arshmallows <b>J</b>ust <b>S</b>o <b>U</b>ranus <b>N</b>otices."),
    card(ul(["All eight words, in order.", "Two M words: Mercury first, Mars fourth.", "Say it to your partner twice without looking."]), title="SUCCESS CHECKLIST") +
    card("Memory tip: a picture you can SEE beats a sentence you can only say. Draw a tiny sketch of your sentence in the margin.", cls="light", title="WHY SILLY WORKS"),
    ratio="1.5fr 1fr"), kicker="CREATE · 3 MINUTES", page=8, timer=180,
    strat=("SHOW CALL", "Spin the machine twice for laughs, then: 'Beat it.' Two student mnemonics read aloud; class says the planets back in order.", "Check: first letters M V E M J S U N, in that order. A mnemonic with the letters in the wrong order is funny but useless."),
    bloom=("CREATE", "What makes a memory tool work?", "It links something hard to remember to something easy and vivid. The first letters match the planet order, and the silly picture makes the sentence stick.")))

S.append(slide("Build the Solar System · drag the planets into order",
    '<div style="height:100%;display:flex;flex-direction:column;gap:10px">' + card(drag_order([("Mercury", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#B9B2A8,#6E675F)"></span>'),("Venus", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#F1D9A6,#B98A3B)"></span>'),("Earth", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#5DA9F5,#1E4F9B)"></span>'),("Mars", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#E07A4F,#8F3A1C)"></span>'),("Jupiter", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#E9C9A0,#A66A3B)"></span>'),("Saturn", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#F0DDA8,#B59651)"></span>'),("Uranus", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#A8E6EA,#3C9DA8)"></span>'),("Neptune", '<span class="dot" style="background:radial-gradient(circle at 35% 32%,#6C8CF5,#223E9E)"></span>')], "Mercury,Venus,Earth,Mars,Jupiter,Saturn,Uranus,Neptune"), cls="sand", title="ONE STUDENT AT THE BOARD · THE CLASS SAYS THE MNEMONIC · EVERYONE CHECKS") +
    '<div style="flex:1;min-height:0">' + cols(card("Drag a planet onto another to swap them. Position 1 is closest to the Sun. Press Check: green is right, red is wrong. Shuffle and send up a second student.", title="HOW IT WORKS", cls="light"),
         qa("Trap to watch for", "The two M planets. Mercury is first, Mars is fourth. A student who swaps them has the mnemonic but not the map: ask them which one is next to Earth."),
         card("Round two, harder: say the order BACKWARDS from Neptune. Round three: which planet has more than 90 moons?", cls="sand", title="IF THEY ARE TOO GOOD"), ratio="1fr 1fr 1fr") + '</div></div>',
    kicker="RETRIEVAL GAME · 3 MINUTES", page=8, timer=180,
    strat=("COLD CALL", "Student at the board drags; before each drop, Cold Call a seated student: 'Is that right? Which letter of your mnemonic is it?'", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. The seated student names the planet and the matching word of their mnemonic."),
    bloom=("REMEMBER", "Name the eight planets in order from the Sun.", "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.")))

# p9 · chili
S.append(slide("Choose your chili", '<div class="chili">' +
    f'<div class="lvl g"><div class="lvl-h"><svg viewBox="0 0 64 64" width="44" height="44"><path d="M22 14c-4 12 0 30 14 40 8 6 18 4 20-3 2-9-9-23-23-31-4-2-8-4-11-6z" fill="#2E9E5B"/><path d="M30 20c-3-5-1-9 3-11-3 1-9 1-12 5 3 1 6 3 9 6z" fill="#3E8E41"/><path d="M27 20c-4 10 0 24 10 32" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none" stroke-linecap="round"/></svg></div>Write one true numerical fact from the data table next to each planet\'s name in the Knight Check key table.{reveal("Model answer", "Mercury: year 0.24. Venus: 12.1 thousand km wide. Earth: 149.6 million km from the Sun. Mars: year 1.88. Jupiter: 139.8 thousand km wide. Saturn: year 29.45. Uranus: 2,867 million km away. Neptune: year 164.79. One number each, with the unit from the heading.")}</div>' +
    f'<div class="lvl o"><div class="lvl-h"><svg viewBox="0 0 64 64" width="44" height="44"><path d="M22 14c-4 12 0 30 14 40 8 6 18 4 20-3 2-9-9-23-23-31-4-2-8-4-11-6z" fill="#F28C28"/><path d="M30 20c-3-5-1-9 3-11-3 1-9 1-12 5 3 1 6 3 9 6z" fill="#3E8E41"/><path d="M27 20c-4 10 0 24 10 32" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none" stroke-linecap="round"/></svg></div>Add the Moon and the asteroid belt to the Peppercorn Walk on page 11, where the scale is 1 metre = 10 million km: how far from Earth would the Moon be at this scale? (Real distance: 384,000 km.) Finish this one after the walk.{reveal("Model answer", "Scale: 1 m = 10 million km, so 1 cm = 100,000 km. 384,000 km ÷ 100,000 = 3.84 cm: the Moon sits about 4 cm from the peppercorn, a speck you could cover with your thumb. The asteroid belt runs from about 30 m to 45 m from the Sun, between Mars at 23 m and Jupiter at 78 m.")}</div>' +
    f'<div class="lvl r"><div class="lvl-h"><svg viewBox="0 0 64 64" width="44" height="44"><path d="M22 14c-4 12 0 30 14 40 8 6 18 4 20-3 2-9-9-23-23-31-4-2-8-4-11-6z" fill="#D7263D"/><path d="M30 20c-3-5-1-9 3-11-3 1-9 1-12 5 3 1 6 3 9 6z" fill="#3E8E41"/><path d="M27 20c-4 10 0 24 10 32" stroke="#fff" stroke-opacity=".35" stroke-width="3" fill="none" stroke-linecap="round"/></svg></div>Write a 3-sentence guided-tour script a spacecraft AI would read as it flies from the Sun to Neptune, using at least four numbers from the table.{reveal("Model answer", "Welcome aboard: we leave the Sun and pass Mercury at 57.9 million km, a rock only 4.9 thousand km wide that races round its star in 0.24 years. After the asteroid belt we meet Jupiter at 778.5 million km, 139.8 thousand km across, wider than eleven Earths. Our journey ends at Neptune, 4,515 million km from the Sun, where one year lasts 164.79 of yours.")}</div></div>',
    kicker="DIFFERENTIATED TASK · TICK YOUR LEVEL · 7 MINUTES", page=9, timer=420,
    strat=("RIGHT IS RIGHT", "Green: a number with its unit. Red: four numbers, three sentences, nothing invented.", "Green model: 'Jupiter is 139.8 thousand km wide.' Red: every number traceable to the table on page 8; if a number is not in the table, it does not go in the story."),
    bloom=("CREATE", "Red chili: what makes a data story true as well as exciting?", "Every number in it comes from the table and is used correctly. Exciting but wrong is not science.")))

# p10 · think deeper
S.append(slide("Think deeper · ANALYZE · distance and the length of a year", rows(
    '<div style="height:100%">' + year_pattern() + '</div>',
    cols(card(big("Mercury orbits the Sun in 0.24 Earth years and Neptune in 164.8. What is the pattern between a planet's distance from the Sun and the length of its year, and why does it happen?"), cls="ink"),
         qa("Reveal a Black Knight answer", "<b>Pattern:</b> the farther a planet is from the Sun, the longer its year, every time, no exceptions: 0.24 at 57.9 million km up to 164.79 at 4,515 million km. <b>Why:</b> two reasons. A farther planet has a much longer path round the Sun (Neptune's orbit is about 78 times longer than Mercury's). And the Sun's gravity is weaker far away, so distant planets move more slowly: Mercury races at 47 km/s, Neptune crawls at 5 km/s. Longer path AND slower speed means a far longer year."), ratio="1fr 1.2fr"),
    ratio="1.05fr 1fr"), kicker="HIGHER-ORDER CHALLENGE · AFTER THE CHILI · 5 MINUTES", page=10, timer=300,
    strat=("STRETCH IT", "'Longer path, yes. Is that the whole reason? What does gravity do to a planet's SPEED far from the Sun?'", "Two reasons together: a farther planet has a longer path, and the Sun's pull is weaker there, so it also moves more slowly. Mercury races at 47 km/s; Neptune crawls at 5 km/s."),
    bloom=("ANALYZE", "What is the pattern in the year lengths, and what causes it?", "The farther a planet is from the Sun, the longer its year: Mercury 0.24, Neptune 164.8. A farther planet has a longer path to travel and feels a weaker pull from the Sun, so it moves more slowly.")))

# p11 · predict before the walk
S.append(slide("Predict before you walk · where would the planets be?", stack(
    viewport(peppercorn_predict()),
    cols(card("Scale: 1 metre = 10 million km. The Sun is a 14 cm ball on the centre circle. Click on the picture to place the class's guesses: Earth first, then Neptune.", cls="sand", title="THE PREDICTION"),
    card("Collect three guesses for Neptune from three tables before revealing. Most will land on the pitch. That gap is the point of the next 15 minutes." +
    '<div class="center" style="margin-top:8px"><button class="reveal" onclick="predictReveal(this)">Reveal the truth</button></div>', title="TEACHER MOVE"),
    qa("Why do nearly all guesses land on the pitch?", "Every picture of the Solar System we have ever seen squashes the distances so the planets fit on one page. Our brains learn the picture, not the space. The walk fixes that.")),
    grow=0, share=58), kicker="PREDICT THEN TEST · 3 MINUTES", page=11, timer=180,
    strat=("EVERYBODY WRITES", "Every student writes a distance for Neptune in metres before anyone clicks. Then three tables place their guess.", "452 m (4,515 million km ÷ 10 million). Almost every guess will be far too short; that gap is the lesson."),
    bloom=("APPLY", "At 1 metre = 10 million km, where should Earth go?", "15 m from the Sun: 149.6 million ÷ 10 million. Most guesses land far too close.")))

# p11 · peppercorn walk
S.append(slide("Do Now · MODEL · The Peppercorn Walk", stack(
    viewport(peppercorn_field()),
    cols(card(ul(["A 14 cm ball for the Sun, a peppercorn for Earth, a 15 m tape or 30 counted paces.", "Works on a corridor as well as a field.", "Keep the class behind the Sun; send one pair out with the peppercorn."]), title="ONE-TEACHER SETUP"),
    card("Scale: 1 meter = 10 million km. Pace to Mars (23 m), then CALCULATE where the rest would be.", cls="sand", title="THE WALK") +
    reveal("Reveal the calculation", "Divide each distance by 10: Mercury 57.9 ÷ 10 = 5.8 m · Venus 10.8 m · Earth 15.0 m · Mars 22.8 m · Jupiter 77.9 m · Saturn 143 m · Uranus 287 m · Neptune 452 m. The Moon: 4 cm from the peppercorn.", tag="ANSWER KEY"),
    card("Roles: pacer, calculator, recorder, checker. Show Call one team's distance sheet on return.", cls="light", title="TEAM SCIENCE")),
    grow=0, share=55), kicker="SCALE MODEL · 15 MINUTES", page=11, timer=900,
    strat=("TEAM SCIENCE", "Share roles, agree, record together. 'Where would Jupiter be? Point.' Make them point past the goal before you reveal.", "78 m: past the goal and into the car park. Neptune 452 m: out of the school gates."),
    bloom=("APPLY", "At this scale, how far away is Neptune? And the nearest star?", "Neptune is 452 m away: 4,515 million ÷ 10 million. Proxima Centauri would be about 4,000 km away, Lisbon to Moscow.")))

S.append(slide("The big idea · space is mostly space", cols(
    fill("After the walk: Neptune would be ______ m away, which is beyond ____________________. Space is mostly ____________________.") +
    reveal("Reveal the sentence", "Neptune would be <b>452</b> m away, which is beyond <b>the school gates</b>. Space is mostly <b>empty space</b>.") +
    card("If a 14 cm Sun sat on the center circle of our soccer field, Earth would be a peppercorn 15 meters away, and Neptune would be a pea 450 meters away, outside the school gates. The Solar System is a handful of specks in an enormous dark.", cls="ink", title="THE BIG IDEA") +
    card("At this scale the nearest star, Proxima Centauri, would be about 4,000 km away, roughly Lisbon to Moscow.", cls="sand", title="AND THE NEXT STAR?"),
    viewport(film("zR3Igc3Rhfg", "To Scale: The Solar System · a real 11 km model in the desert", "7 min")),
    ratio="1fr 1.3fr"), kicker="BIG IDEA · PAYOFF FILM · 10 MINUTES", page=11, timer=600,
    strat=("TURN AND TALK", "The film is the walk you just did, built across 11 km of Nevada desert. After it: 'What did their model show that ours could not?'", "All eight orbits at once, as full circles drawn by car lights at night, with the Sun's true size (1.5 m ball) at the centre. Ours showed the distances; theirs showed the shape of the whole system."),
    bloom=("EVALUATE", "Which model gave better evidence that space is mostly empty: ours or the film's? Why?", "Either, with a reason. Ours, because we felt the distances with our own legs and still could not reach Neptune. The film's, because it showed all eight orbits at once across a desert."),
    notes="The film is 7 minutes; the time-lapse orbit at 5:30 is the moment to protect. Play the first 3 minutes if time is short."))

# p12 · Knight Check
S.append(slide("Knight Check · Lesson 1 · Standard 1, part 1 of 2", cols(
    reveal_swap("Reveal the labeled diagram", img("f47bc98a", 1500), img("7ca37c6a", 1500)) ,
    checklist(["All 8 planets, the Sun, the Moon and the asteroid belt are named.", "Planet families A and B are named on the diagram."], lead="1. LABEL IT · every numbered object, from memory") +
    reveal("Reveal the key", "1 Sun · 2 Mercury · 3 Venus · 4 Earth · 5 the Moon · 6 Mars · 7 asteroid belt · 8 Jupiter · 9 Saturn · 10 Uranus · 11 Neptune. Family A: inner (rocky) planets. Family B: outer (giant) planets.", tag="ANSWER KEY") +
    qa("2. ODD ONE OUT · i: Mars, Venus, Jupiter, Mercury · ii: the Moon, Europa, Ceres, Titan", "i: <b>Jupiter</b>, the only outer planet (a gas giant); the others are rocky inner planets. ii: <b>Ceres</b>, a dwarf planet in the asteroid belt that orbits the Sun; the others are moons that orbit planets.", num=2) +
    qa("3. Explain the difference between a planet, a moon and an asteroid. Use 'orbit' at least twice.", "A planet is a large round world that orbits the Sun and has cleared its path. A moon orbits a planet, not the Sun directly. An asteroid is a small rocky object that orbits the Sun but is far too small to be a planet; millions of them form the asteroid belt.", num=3),
    ratio="1.25fr 1fr"), kicker="ASSESSMENT · 10 MINUTES", page=12, timer=600,
    strat=("NO OPT OUT", "Books closed. Blue Knight: 2 science words in context and 1 piece of evidence. Black Knight: 3 words, 2 pieces of evidence, the why.", "Science words to listen for: orbit, planet, moon, asteroid belt, comet, scale. Evidence: a number from the table (a distance, a diameter, a year length). The why: the farther from the Sun, the longer the year."),
    notes="Rubric page 3. Press the orange button under the diagram (or A) to swap the blank diagram for the labeled one when marking."))

S.append(slide("Exit game · Knight round · whiteboards up on three",
    quiz_block([["Fourth planet from the Sun?", "Mars."], ["What lies between Mars and Jupiter?", "The asteroid belt."], ["What does a moon orbit?", "A planet, which orbits the Sun."],
                ["How much of the Solar System's matter is in the Sun?", "More than 99%."], ["At 1 m = 10 million km, how far was Earth from the Sun?", "15 metres."], ["Finish the sentence: space is mostly…", "…space. Empty."]]),
    kicker="PLENARY · 3 MINUTES · BACK TO THE SUCCESS CRITERIA",
    strat=("COLD CALL + WHITEBOARDS", "Start, read the question, boards up on three. Tap the table that was first AND right. Show answer, next. Six questions, one class score, one badge.", "Answers appear on screen after each 20-second round. Tap the table button only when the board is right; a fast wrong answer scores nothing."),
    bloom=("REMEMBER", "Six quick checks: what are today's core facts?", "The eight planets in order. The Sun is a star holding over 99% of the mass. Moons orbit planets; planets orbit the Sun. The asteroid belt lies between Mars and Jupiter. Comets grow tails near the Sun. Space is mostly empty."),
    notes="Each question runs a 20-second bar. The score is for the whole class, so tables compete to earn it, not against each other. Badge appears at 5 or 6 points."))

doc = build(N, TITLE, "\n".join(S))
size = write("/home/claude/ppp/out/Planets_Pulls_Power_Lesson_1_Slideshow.html", doc)
print("L1 v2", len(S), "slides", round(size/1e6, 2), "MB")
