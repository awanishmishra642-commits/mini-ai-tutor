"""Topic data for the Mini AI Tutor.

Each topic is a dictionary with:
- eli5: a 2-3 line explanation in very simple words
- detail: a list of points explaining the topic properly
- quiz: 3 questions, each with options, the correct answer, and why

This file is only data. The flow (explain -> quiz -> feedback -> score)
lives in tutor.py, so adding a new topic means adding one entry here.
"""

TOPICS = {
    "photosynthesis": {
        "title": "Photosynthesis",
        "eli5": (
            "Plants make their own food using sunlight, water and air. "
            "Think of a leaf as a tiny kitchen: sunlight is the gas stove, "
            "and the plant cooks sugar for itself."
        ),
        "detail": [
            "Photosynthesis happens in chloroplasts, the green parts of leaf cells.",
            "The green pigment chlorophyll captures sunlight energy.",
            "Inputs: carbon dioxide from air + water from roots + sunlight.",
            "Outputs: glucose (sugar, the plant's food) + oxygen released into the air.",
            "Equation: 6CO2 + 6H2O + sunlight -> C6H12O6 + 6O2.",
            "Almost all life on Earth depends on this oxygen and food chain.",
        ],
        "quiz": [
            {
                "question": "Which pigment captures sunlight in a leaf?",
                "options": ["Melanin", "Chlorophyll", "Haemoglobin"],
                "answer": "Chlorophyll",
                "why": "Chlorophyll is the green pigment in chloroplasts that absorbs sunlight.",
            },
            {
                "question": "What gas do plants release during photosynthesis?",
                "options": ["Carbon dioxide", "Nitrogen", "Oxygen"],
                "answer": "Oxygen",
                "why": "Oxygen is released as a by-product when water molecules are split.",
            },
            {
                "question": "What is the main food product of photosynthesis?",
                "options": ["Glucose", "Protein", "Starch only"],
                "answer": "Glucose",
                "why": "The plant first makes glucose; extra glucose is stored as starch.",
            },
        ],
    },
    "fractions": {
        "title": "Fractions",
        "eli5": (
            "A fraction is a piece of a whole thing, like one slice of a pizza. "
            "The bottom number says how many equal slices the pizza was cut into, "
            "and the top number says how many slices you have."
        ),
        "detail": [
            "A fraction is written as numerator / denominator, e.g. 3/4.",
            "Denominator (bottom): total equal parts the whole is divided into.",
            "Numerator (top): how many of those parts you are talking about.",
            "To add fractions, first make the denominators equal (common denominator).",
            "Example: 1/2 + 1/4 = 2/4 + 1/4 = 3/4.",
            "A fraction can be simplified by dividing top and bottom by the same number: 6/8 = 3/4.",
        ],
        "quiz": [
            {
                "question": "In 3/4, what does the 4 tell you?",
                "options": [
                    "Parts you have",
                    "Total equal parts",
                    "Nothing, it is decoration",
                ],
                "answer": "Total equal parts",
                "why": "The denominator (bottom number) is the total number of equal parts.",
            },
            {
                "question": "What is 1/2 + 1/4?",
                "options": ["2/6", "3/4", "1/8"],
                "answer": "3/4",
                "why": "1/2 = 2/4, so 2/4 + 1/4 = 3/4. Denominators must match before adding.",
            },
            {
                "question": "Which fraction equals 6/8 in simplest form?",
                "options": ["3/4", "2/3", "6/8 cannot be simplified"],
                "answer": "3/4",
                "why": "Divide top and bottom by 2: 6/8 = 3/4.",
            },
        ],
    },
    "newtons laws": {
        "title": "Newton's Laws of Motion",
        "eli5": (
            "Newton's laws explain why things move or stop. A ball keeps rolling "
            "until something stops it, a harder push makes it go faster, and "
            "every push gets a push back."
        ),
        "detail": [
            "First law (inertia): an object stays at rest or keeps moving unless a force acts on it.",
            "Second law: Force = mass x acceleration (F = ma). More force or less mass means more acceleration.",
            "Third law: every action has an equal and opposite reaction.",
            "Example of first law: you lurch forward when a bus brakes suddenly.",
            "Example of third law: a rocket pushes gas down, gas pushes rocket up.",
            "Friction is the force that usually stops moving objects in daily life.",
        ],
        "quiz": [
            {
                "question": "A rolling ball eventually stops mainly because of which force?",
                "options": ["Gravity only", "Friction", "Magnetism"],
                "answer": "Friction",
                "why": "Friction with the ground and air slows the ball until it stops.",
            },
            {
                "question": "If force doubles and mass stays the same, acceleration will:",
                "options": ["Halve", "Stay the same", "Double"],
                "answer": "Double",
                "why": "F = ma, so acceleration is directly proportional to force.",
            },
            {
                "question": "A rocket moves up because:",
                "options": [
                    "It is lighter than air",
                    "Gas pushed down pushes the rocket up (third law)",
                    "Gravity switches off",
                ],
                "answer": "Gas pushed down pushes the rocket up (third law)",
                "why": "Action: rocket pushes gas down. Reaction: gas pushes rocket up.",
            },
        ],
    },
    "water cycle": {
        "title": "The Water Cycle",
        "eli5": (
            "Water keeps going around and around: the Sun heats lakes and oceans, "
            "water rises as invisible vapour, cools into clouds, falls as rain, "
            "and collects again. Same water, endless loop."
        ),
        "detail": [
            "Evaporation: the Sun's heat turns liquid water from oceans, lakes and rivers into water vapour.",
            "Transpiration: plants also release water vapour from their leaves.",
            "Condensation: vapour cools high in the sky and forms tiny droplets - clouds.",
            "Precipitation: droplets join, get heavy, and fall as rain, snow or hail.",
            "Collection: water gathers in rivers, lakes, oceans and underground, and the cycle repeats.",
            "The water you drink today may once have been in a dinosaur's lake - it is recycled, not created.",
        ],
        "quiz": [
            {
                "question": "What turns liquid water into water vapour?",
                "options": ["Wind only", "The Sun's heat (evaporation)", "Moonlight"],
                "answer": "The Sun's heat (evaporation)",
                "why": "Heat gives water molecules energy to escape as vapour.",
            },
            {
                "question": "Clouds form when water vapour:",
                "options": ["Heats up more", "Cools and condenses into droplets", "Turns into ice instantly"],
                "answer": "Cools and condenses into droplets",
                "why": "Cooling vapour condenses around tiny dust particles, forming cloud droplets.",
            },
            {
                "question": "Rain, snow and hail falling from clouds is called:",
                "options": ["Precipitation", "Evaporation", "Collection"],
                "answer": "Precipitation",
                "why": "Precipitation is any water falling from the sky to the ground.",
            },
        ],
    },
    "electricity": {
        "title": "Electricity Basics",
        "eli5": (
            "Electricity is tiny particles called electrons moving through a wire, "
            "like water flowing through a pipe. A battery is the pump that pushes "
            "them, and a bulb glows when they pass through it."
        ),
        "detail": [
            "Current is the flow of electrons through a conductor like copper wire, measured in amperes (A).",
            "Voltage is the push behind the flow, like water pressure in a pipe, measured in volts (V).",
            "Resistance slows the flow, like a narrow pipe, measured in ohms.",
            "Ohm's law connects them: Voltage = Current x Resistance (V = IR).",
            "A circuit must be a closed loop - break the loop (switch off) and current stops.",
            "Conductors (metals) let electrons flow easily; insulators (rubber, plastic) block them.",
        ],
        "quiz": [
            {
                "question": "Electric current is the flow of:",
                "options": ["Protons", "Electrons", "Light"],
                "answer": "Electrons",
                "why": "In a wire, moving electrons carry the current.",
            },
            {
                "question": "If voltage is 12V and resistance is 4 ohms, current is:",
                "options": ["48A", "3A", "16A"],
                "answer": "3A",
                "why": "Ohm's law: I = V / R = 12 / 4 = 3 amperes.",
            },
            {
                "question": "Which material is an insulator?",
                "options": ["Copper", "Rubber", "Aluminium"],
                "answer": "Rubber",
                "why": "Rubber blocks electron flow, which is why wires are coated with it.",
            },
        ],
    },
    "solar system": {
        "title": "The Solar System",
        "eli5": (
            "Our solar system is the Sun in the middle with eight planets going "
            "around it, like runners on a round track. Earth is the third runner, "
            "at just the right distance - not too hot, not too cold."
        ),
        "detail": [
            "The Sun holds 99.8% of the solar system's mass; its gravity keeps planets in orbit.",
            "Eight planets in order: Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune.",
            "The first four are small rocky planets; the last four are giant gas/ice planets.",
            "Jupiter is the biggest planet - over 1,300 Earths could fit inside it.",
            "Earth is in the 'Goldilocks zone' where liquid water can exist on the surface.",
            "A year is one full orbit around the Sun; a day is one spin on the planet's axis.",
        ],
        "quiz": [
            {
                "question": "Which planet is closest to the Sun?",
                "options": ["Venus", "Mercury", "Mars"],
                "answer": "Mercury",
                "why": "Mercury is the first planet from the Sun, followed by Venus, then Earth.",
            },
            {
                "question": "Which is the largest planet in our solar system?",
                "options": ["Saturn", "Neptune", "Jupiter"],
                "answer": "Jupiter",
                "why": "Jupiter is so big that all other planets could fit inside it.",
            },
            {
                "question": "What keeps planets orbiting the Sun?",
                "options": ["Magnetism", "The Sun's gravity", "Solar wind pushing them"],
                "answer": "The Sun's gravity",
                "why": "The Sun's huge mass creates gravity that holds planets in their orbits.",
            },
        ],
    },
}
