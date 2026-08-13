"""
Seed script: populates the SQLite database with a Spanish course,
units, skills, lessons, exercises, the main user, and seeded
leaderboard opponents.

Run directly:  python -m app.seed
"""
from datetime import date
from .database import SessionLocal, Base, engine
from . import models


def seed():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # ──────────────────────────────────────────────
    # COURSE
    # ──────────────────────────────────────────────
    course = models.Course(
        name="Spanish",
        flag_emoji="🇪🇸",
        description="Learn Spanish from scratch",
        language_code="es",
    )
    db.add(course)
    db.flush()

    # ──────────────────────────────────────────────
    # UNIT 1 — Basics
    # ──────────────────────────────────────────────
    unit1 = models.Unit(
        course_id=course.id,
        title="Unit 1: Basics",
        description="Start your Spanish journey with essential greetings and introductions.",
        order_index=1,
        color="#58CC02",
        guidebook_text="""## Unit 1 Guide — Basics

**Key Vocabulary:**
- Hola → Hello
- Adiós → Goodbye  
- Buenos días → Good morning
- Buenas noches → Good night
- Por favor → Please
- Gracias → Thank you

**Grammar Tip:** In Spanish, adjectives usually come *after* the noun. 
For example: "El gato negro" (The black cat).

**Pronunciation:** The letter 'ñ' sounds like 'ny' in canyon.
""",
    )
    db.add(unit1)
    db.flush()

    # ── Skill 1: Greetings ──
    skill1 = models.Skill(
        unit_id=unit1.id, title="Greetings", icon_emoji="👋",
        order_index=1, xp_per_lesson=10, total_lessons=3,
    )
    db.add(skill1)
    db.flush()
    _make_greetings_lessons(db, skill1.id)

    # ── Skill 2: Animals ──
    skill2 = models.Skill(
        unit_id=unit1.id, title="Animals", icon_emoji="🐱",
        order_index=2, xp_per_lesson=10, total_lessons=3,
    )
    db.add(skill2)
    db.flush()
    _make_animals_lessons(db, skill2.id)

    # ── Skill 3: Colors ──
    skill3 = models.Skill(
        unit_id=unit1.id, title="Colors", icon_emoji="🎨",
        order_index=3, xp_per_lesson=10, total_lessons=3,
    )
    db.add(skill3)
    db.flush()
    _make_colors_lessons(db, skill3.id)

    # ── Checkpoint ──
    skill_cp1 = models.Skill(
        unit_id=unit1.id, title="Checkpoint", icon_emoji="⭐",
        order_index=4, xp_per_lesson=15, total_lessons=1,
        is_checkpoint=True,
    )
    db.add(skill_cp1)
    db.flush()
    _make_checkpoint_lesson(db, skill_cp1.id, 1)

    # ──────────────────────────────────────────────
    # UNIT 2 — Family
    # ──────────────────────────────────────────────
    unit2 = models.Unit(
        course_id=course.id,
        title="Unit 2: Family",
        description="Talk about your family in Spanish.",
        order_index=2,
        color="#FF9600",
        guidebook_text="""## Unit 2 Guide — Family

**Key Vocabulary:**
- Madre → Mother
- Padre → Father
- Hermano → Brother
- Hermana → Sister
- Abuelo → Grandfather
- Abuela → Grandmother

**Grammar Tip:** Use "mi" for my (singular) and "mis" for my (plural).
- Mi madre → My mother
- Mis padres → My parents

**Numbers 1–5:** uno, dos, tres, cuatro, cinco
""",
    )
    db.add(unit2)
    db.flush()

    # ── Skill 4: Family Members ──
    skill4 = models.Skill(
        unit_id=unit2.id, title="Family", icon_emoji="👨‍👩‍👧",
        order_index=1, xp_per_lesson=12, total_lessons=3,
    )
    db.add(skill4)
    db.flush()
    _make_family_lessons(db, skill4.id)

    # ── Skill 5: Numbers ──
    skill5 = models.Skill(
        unit_id=unit2.id, title="Numbers", icon_emoji="🔢",
        order_index=2, xp_per_lesson=12, total_lessons=3,
    )
    db.add(skill5)
    db.flush()
    _make_numbers_lessons(db, skill5.id)

    # ── Checkpoint ──
    skill_cp2 = models.Skill(
        unit_id=unit2.id, title="Checkpoint", icon_emoji="⭐",
        order_index=3, xp_per_lesson=15, total_lessons=1,
        is_checkpoint=True,
    )
    db.add(skill_cp2)
    db.flush()
    _make_checkpoint_lesson(db, skill_cp2.id, 2)

    # ──────────────────────────────────────────────
    # UNIT 3 — Food & Drink
    # ──────────────────────────────────────────────
    unit3 = models.Unit(
        course_id=course.id,
        title="Unit 3: Food & Drink",
        description="Order food and drinks at a Spanish restaurant.",
        order_index=3,
        color="#1CB0F6",
        guidebook_text="""## Unit 3 Guide — Food & Drink

**Key Vocabulary:**
- Manzana → Apple
- Pan → Bread
- Agua → Water
- Leche → Milk
- Pollo → Chicken
- Arroz → Rice

**Useful Phrases:**
- Quiero... → I want...
- ¿Cuánto cuesta? → How much does it cost?
- La cuenta, por favor → The bill, please
""",
    )
    db.add(unit3)
    db.flush()

    # ── Skill 6: Food ──
    skill6 = models.Skill(
        unit_id=unit3.id, title="Food", icon_emoji="🍎",
        order_index=1, xp_per_lesson=14, total_lessons=3,
    )
    db.add(skill6)
    db.flush()
    _make_food_lessons(db, skill6.id)

    # ── Skill 7: Restaurant ──
    skill7 = models.Skill(
        unit_id=unit3.id, title="Restaurant", icon_emoji="🍽️",
        order_index=2, xp_per_lesson=14, total_lessons=3,
    )
    db.add(skill7)
    db.flush()
    _make_restaurant_lessons(db, skill7.id)

    # ── Checkpoint ──
    skill_cp3 = models.Skill(
        unit_id=unit3.id, title="Checkpoint", icon_emoji="⭐",
        order_index=3, xp_per_lesson=15, total_lessons=1,
        is_checkpoint=True,
    )
    db.add(skill_cp3)
    db.flush()
    _make_checkpoint_lesson(db, skill_cp3.id, 3)

    # ──────────────────────────────────────────────
    # FRENCH COURSE 🇫🇷
    # ──────────────────────────────────────────────
    fr_course = models.Course(
        name="French",
        flag_emoji="🇫🇷",
        description="Learn French from scratch",
        language_code="fr",
    )
    db.add(fr_course)
    db.flush()
    _make_french_course(db, fr_course.id)

    # ──────────────────────────────────────────────
    # GERMAN COURSE 🇩🇪
    # ──────────────────────────────────────────────
    de_course = models.Course(
        name="German",
        flag_emoji="🇩🇪",
        description="Learn German from scratch",
        language_code="de",
    )
    db.add(de_course)
    db.flush()
    _make_german_course(db, de_course.id)

    # ──────────────────────────────────────────────
    # JAPANESE COURSE 🇯🇵
    # ──────────────────────────────────────────────
    ja_course = models.Course(
        name="Japanese",
        flag_emoji="🇯🇵",
        description="Learn Japanese essentials",
        language_code="ja",
    )
    db.add(ja_course)
    db.flush()
    _make_japanese_course(db, ja_course.id)

    # ──────────────────────────────────────────────
    # HINDI COURSE 🇮🇳
    # ──────────────────────────────────────────────
    hi_course = models.Course(
        name="Hindi",
        flag_emoji="🇮🇳",
        description="Learn Hindi from scratch",
        language_code="hi",
    )
    db.add(hi_course)
    db.flush()
    _make_hindi_course(db, hi_course.id)

    db.flush()

    # ──────────────────────────────────────────────
    # MAIN USER
    # ──────────────────────────────────────────────
    today = date.today().isoformat()
    from . import crud
    user = models.User(
        username="learner",
        email="learner@duolingo.com",
        password_hash=crud.hash_password("password123"),
        avatar_url="",
        total_xp=340,
        current_streak=7,
        longest_streak=14,
        last_activity_date=today,
        hearts=5,
        gems=650,
        daily_xp_goal=50,
        today_xp=20,
        last_xp_reset_date=today,
    )
    db.add(user)
    db.flush()

    # Give user progress on first 2 skills (partially complete)
    prog1 = models.UserProgress(
        user_id=user.id, skill_id=skill1.id,
        lessons_completed=3, total_lessons=3,
        crown_level=5, is_completed=True, last_accuracy=0.9,
        accuracy=0.9, attempts=15, correct_answers=14, current_level=3, xp=30,
    )
    prog2 = models.UserProgress(
        user_id=user.id, skill_id=skill2.id,
        lessons_completed=2, total_lessons=3,
        crown_level=3, is_completed=False, last_accuracy=0.7,
        accuracy=0.7, attempts=10, correct_answers=7, current_level=2, xp=20,
    )
    db.add_all([prog1, prog2])

    # XP events
    db.add(models.XPEvent(user_id=user.id, amount=30, reason="lesson_complete"))
    db.add(models.XPEvent(user_id=user.id, amount=10, reason="lesson_complete"))

    # ──────────────────────────────────────────────
    # LEADERBOARD (seeded opponents)
    # ──────────────────────────────────────────────
    lb_user = models.LeaderboardUser(
        username="learner",
        avatar_url="",
        total_xp=user.total_xp,
        country_flag="🌍",
        current_streak=user.current_streak,
        is_real_user=True,
        user_id=user.id,
    )
    db.add(lb_user)

    opponents = [
        ("María", "🇪🇸", 520, 12, "🦉"),
        ("Lucas", "🇧🇷", 480, 9, "🔥"),
        ("Yuki", "🇯🇵", 410, 5, "⭐"),
        ("Emma", "🇺🇸", 390, 3, "🌸"),
        ("Priya", "🇮🇳", 370, 7, "💫"),
        ("Carlos", "🇲🇽", 355, 4, "🎯"),
        ("Anna", "🇩🇪", 290, 2, "🌟"),
        ("Jun", "🇰🇷", 260, 11, "🎪"),
        ("Sofia", "🇮🇹", 220, 6, "🎨"),
        ("Max", "🇫🇷", 180, 1, "🚀"),
        ("Aiko", "🇯🇵", 160, 8, "🌺"),
        ("Diego", "🇦🇷", 145, 3, "⚡"),
        ("Lena", "🇷🇺", 120, 5, "🌙"),
        ("Tom", "🇬🇧", 95, 2, "🏆"),
        ("Mei", "🇨🇳", 75, 0, "🎭"),
    ]
    flags = ["🇪🇸", "🇧🇷", "🇯🇵", "🇺🇸", "🇮🇳", "🇲🇽", "🇩🇪", "🇰🇷", "🇮🇹", "🇫🇷",
             "🇯🇵", "🇦🇷", "🇷🇺", "🇬🇧", "🇨🇳"]
    for i, (name, flag, xp, streak, _) in enumerate(opponents):
        db.add(models.LeaderboardUser(
            username=name, avatar_url="",
            total_xp=xp, country_flag=flag,
            current_streak=streak, is_real_user=False,
        ))

    db.commit()
    print("Database seeded successfully!")
    db.close()


# ────────────────────────────────────────────────────────────
# Lesson / Exercise factory helpers
# ────────────────────────────────────────────────────────────

def _add_lesson(db, skill_id, order_index, title, difficulty, exercises_data):
    lesson = models.Lesson(
        skill_id=skill_id, order_index=order_index,
        title=title, difficulty=difficulty,
    )
    db.add(lesson)
    db.flush()
    for i, ex in enumerate(exercises_data):
        exercise = models.Exercise(
            lesson_id=lesson.id,
            order_index=i + 1,
            type=ex["type"],
            difficulty=ex.get("difficulty", difficulty),
            prompt=ex["prompt"],
            correct_answer=ex["correct_answer"],
            explanation=ex.get("explanation", ""),
            options=ex.get("options", []),
            word_bank=ex.get("word_bank", []),
            pairs=ex.get("pairs", []),
        )
        db.add(exercise)
    db.flush()


def _make_greetings_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Hello & Goodbye", 1, [
        {"type": "multiple_choice", "prompt": "What does 'Hola' mean?",
         "correct_answer": "Hello", "options": ["Hello", "Goodbye", "Thank you", "Please"],
         "explanation": "'Hola' is the most common Spanish greeting."},
        {"type": "multiple_choice", "prompt": "How do you say 'Goodbye' in Spanish?",
         "correct_answer": "Adiós", "options": ["Hola", "Adiós", "Gracias", "Buenos días"],
         "explanation": "'Adiós' means goodbye in Spanish."},
        {"type": "word_bank", "prompt": "Arrange: 'Good morning' in Spanish",
         "correct_answer": "Buenos días",
         "word_bank": ["Buenos", "días", "noches", "tardes", "Hola"],
         "explanation": "'Buenos días' literally means 'good days'."},
        {"type": "fill_blank", "prompt": "_____ means 'Thank you' in Spanish. (G_____ )",
         "correct_answer": "Gracias",
         "explanation": "'Gracias' is how you say thank you in Spanish."},
        {"type": "type_answer", "prompt": "How do you say 'Please' in Spanish?",
         "correct_answer": "Por favor",
         "explanation": "'Por favor' means please. It's very important to be polite!"},
    ])
    _add_lesson(db, skill_id, 2, "Good Morning & Night", 1, [
        {"type": "multiple_choice", "prompt": "What does 'Buenos días' mean?",
         "correct_answer": "Good morning", "options": ["Good morning", "Good night", "Good evening", "Hello"],
         "explanation": "'Buenos días' = Good morning (literally 'good days')."},
        {"type": "multiple_choice", "prompt": "How do you say 'Good night' in Spanish?",
         "correct_answer": "Buenas noches", "options": ["Buenos días", "Buenas tardes", "Buenas noches", "Hola"],
         "explanation": "'Buenas noches' is used to say good night."},
        {"type": "word_bank", "prompt": "Arrange: Say 'Good afternoon'",
         "correct_answer": "Buenas tardes",
         "word_bank": ["Buenas", "tardes", "días", "noches", "noches"],
         "explanation": "'Buenas tardes' means good afternoon/evening."},
        {"type": "match_pairs", "prompt": "Match the Spanish greetings to their meanings",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Hola", "right": "Hello"},
             {"left": "Adiós", "right": "Goodbye"},
             {"left": "Gracias", "right": "Thank you"},
             {"left": "Por favor", "right": "Please"},
         ]},
        {"type": "fill_blank", "prompt": "Buenas _____ means 'good afternoon'.",
         "correct_answer": "tardes",
         "explanation": "Tardes comes from 'tarde' which means late/afternoon."},
    ])
    _add_lesson(db, skill_id, 3, "Introductions", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'My name is...' in Spanish?",
         "correct_answer": "Me llamo...", "options": ["Me llamo...", "Me gusta...", "Tengo...", "Soy de..."],
         "explanation": "'Me llamo' literally means 'I call myself'."},
        {"type": "word_bank", "prompt": "Arrange: 'I am from Spain'",
         "correct_answer": "Soy de España",
         "word_bank": ["Soy", "de", "España", "México", "me", "llamo"],
         "explanation": "'Soy de' means 'I am from'."},
        {"type": "fill_blank", "prompt": "¿Cómo te _____? (How are you?)",
         "correct_answer": "llamas",
         "explanation": "'¿Cómo te llamas?' means 'What is your name?' (literally 'How do you call yourself?')."},
        {"type": "type_answer", "prompt": "How do you say 'Nice to meet you' in Spanish?",
         "correct_answer": "Mucho gusto",
         "explanation": "'Mucho gusto' means 'Nice to meet you' / 'Much pleasure'."},
        {"type": "match_pairs", "prompt": "Match greetings to translations",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Me llamo", "right": "My name is"},
             {"left": "Soy de", "right": "I am from"},
             {"left": "Mucho gusto", "right": "Nice to meet you"},
             {"left": "¿Cómo estás?", "right": "How are you?"},
         ]},
    ])


def _make_animals_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Pets", 1, [
        {"type": "multiple_choice", "prompt": "What does 'El perro' mean?",
         "correct_answer": "The dog", "options": ["The dog", "The cat", "The bird", "The fish"],
         "explanation": "'Perro' means dog in Spanish."},
        {"type": "multiple_choice", "prompt": "How do you say 'The cat' in Spanish?",
         "correct_answer": "El gato", "options": ["El perro", "El gato", "El pájaro", "El pez"],
         "explanation": "'Gato' means cat. Note: 'El' is the masculine article."},
        {"type": "word_bank", "prompt": "Arrange: 'The bird is red'",
         "correct_answer": "El pájaro es rojo",
         "word_bank": ["El", "pájaro", "es", "rojo", "azul", "gato"],
         "explanation": "'Pájaro' means bird. 'Es' means 'is'. 'Rojo' means red."},
        {"type": "fill_blank", "prompt": "El _____ es grande. (The dog is big.)",
         "correct_answer": "perro",
         "explanation": "Perro = dog, grande = big."},
        {"type": "type_answer", "prompt": "How do you say 'The fish' in Spanish?",
         "correct_answer": "El pez",
         "explanation": "'Pez' is the word for fish in Spanish."},
    ])
    _add_lesson(db, skill_id, 2, "Wild Animals", 1, [
        {"type": "multiple_choice", "prompt": "What is 'El tigre'?",
         "correct_answer": "The tiger", "options": ["The lion", "The tiger", "The bear", "The elephant"],
         "explanation": "'Tigre' means tiger — very similar to English!"},
        {"type": "multiple_choice", "prompt": "How do you say 'The bear'?",
         "correct_answer": "El oso", "options": ["El tigre", "El oso", "El elefante", "El lobo"],
         "explanation": "'Oso' means bear in Spanish."},
        {"type": "match_pairs", "prompt": "Match animals to translations",
         "correct_answer": "matched",
         "pairs": [
             {"left": "El perro", "right": "The dog"},
             {"left": "El gato", "right": "The cat"},
             {"left": "El oso", "right": "The bear"},
             {"left": "El pájaro", "right": "The bird"},
         ]},
        {"type": "word_bank", "prompt": "Arrange: 'The elephant is big'",
         "correct_answer": "El elefante es grande",
         "word_bank": ["El", "elefante", "es", "grande", "pequeño", "tigre"],
         "explanation": "Elefante = elephant, grande = big."},
        {"type": "fill_blank", "prompt": "El _____ es feroz. (The tiger is fierce.)",
         "correct_answer": "tigre"},
    ])
    _add_lesson(db, skill_id, 3, "Describing Animals", 2, [
        {"type": "multiple_choice", "prompt": "What does 'grande' mean?",
         "correct_answer": "Big", "options": ["Small", "Big", "Fast", "Slow"],
         "explanation": "'Grande' means big or large in Spanish."},
        {"type": "word_bank", "prompt": "Arrange: 'The small cat is white'",
         "correct_answer": "El gato pequeño es blanco",
         "word_bank": ["El", "gato", "pequeño", "es", "blanco", "negro", "grande"],
         "explanation": "Pequeño = small, blanco = white."},
        {"type": "fill_blank", "prompt": "El perro es _____ y rápido. (The dog is big and fast.)",
         "correct_answer": "grande"},
        {"type": "type_answer", "prompt": "How do you say 'The black cat'?",
         "correct_answer": "El gato negro",
         "explanation": "In Spanish, adjectives come after the noun: gato negro (cat black)."},
        {"type": "match_pairs", "prompt": "Match adjectives to their meanings",
         "correct_answer": "matched",
         "pairs": [
             {"left": "grande", "right": "big"},
             {"left": "pequeño", "right": "small"},
             {"left": "rápido", "right": "fast"},
             {"left": "lento", "right": "slow"},
         ]},
    ])


def _make_colors_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Basic Colors", 1, [
        {"type": "multiple_choice", "prompt": "What does 'rojo' mean?",
         "correct_answer": "Red", "options": ["Red", "Blue", "Green", "Yellow"],
         "explanation": "'Rojo' means red in Spanish."},
        {"type": "multiple_choice", "prompt": "How do you say 'Blue'?",
         "correct_answer": "Azul", "options": ["Rojo", "Azul", "Verde", "Amarillo"],
         "explanation": "'Azul' means blue. It's the same in many languages!"},
        {"type": "match_pairs", "prompt": "Match colors to their Spanish names",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Rojo", "right": "Red"},
             {"left": "Azul", "right": "Blue"},
             {"left": "Verde", "right": "Green"},
             {"left": "Amarillo", "right": "Yellow"},
         ]},
        {"type": "fill_blank", "prompt": "El cielo es _____. (The sky is blue.)",
         "correct_answer": "azul"},
        {"type": "word_bank", "prompt": "Arrange: 'The apple is red'",
         "correct_answer": "La manzana es roja",
         "word_bank": ["La", "manzana", "es", "roja", "azul", "grande", "verde"]},
    ])
    _add_lesson(db, skill_id, 2, "More Colors", 1, [
        {"type": "multiple_choice", "prompt": "What is 'blanco'?",
         "correct_answer": "White", "options": ["Black", "White", "Purple", "Orange"],
         "explanation": "'Blanco' means white."},
        {"type": "multiple_choice", "prompt": "How do you say 'Black'?",
         "correct_answer": "Negro", "options": ["Blanco", "Negro", "Naranja", "Morado"],
         "explanation": "'Negro' means black."},
        {"type": "match_pairs", "prompt": "Match more colors",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Blanco", "right": "White"},
             {"left": "Negro", "right": "Black"},
             {"left": "Naranja", "right": "Orange"},
             {"left": "Morado", "right": "Purple"},
         ]},
        {"type": "fill_blank", "prompt": "La noche es _____. (The night is black.)",
         "correct_answer": "negra"},
        {"type": "type_answer", "prompt": "How do you say 'Orange' in Spanish?",
         "correct_answer": "Naranja"},
    ])
    _add_lesson(db, skill_id, 3, "Colors in Context", 2, [
        {"type": "word_bank", "prompt": "Arrange: 'The green bird is beautiful'",
         "correct_answer": "El pájaro verde es hermoso",
         "word_bank": ["El", "pájaro", "verde", "es", "hermoso", "feo", "rojo"]},
        {"type": "multiple_choice", "prompt": "El pájaro es _____ (yellow)",
         "correct_answer": "amarillo", "options": ["rojo", "azul", "amarillo", "verde"]},
        {"type": "fill_blank", "prompt": "La hierba es _____. (The grass is green.)",
         "correct_answer": "verde"},
        {"type": "type_answer", "prompt": "What color is 'morado'?",
         "correct_answer": "Purple"},
        {"type": "match_pairs", "prompt": "Complete color review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Rojo", "right": "Red"},
             {"left": "Azul", "right": "Blue"},
             {"left": "Naranja", "right": "Orange"},
             {"left": "Morado", "right": "Purple"},
         ]},
    ])


def _make_family_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Parents & Siblings", 1, [
        {"type": "multiple_choice", "prompt": "What does 'madre' mean?",
         "correct_answer": "Mother", "options": ["Father", "Mother", "Sister", "Brother"],
         "explanation": "'Madre' means mother. 'Padre' means father."},
        {"type": "multiple_choice", "prompt": "How do you say 'Brother'?",
         "correct_answer": "Hermano", "options": ["Hermana", "Hermano", "Padre", "Madre"],
         "explanation": "'Hermano' = brother, 'Hermana' = sister."},
        {"type": "match_pairs", "prompt": "Match family members",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Madre", "right": "Mother"},
             {"left": "Padre", "right": "Father"},
             {"left": "Hermano", "right": "Brother"},
             {"left": "Hermana", "right": "Sister"},
         ]},
        {"type": "fill_blank", "prompt": "Mi _____ se llama María. (My mother's name is María.)",
         "correct_answer": "madre"},
        {"type": "word_bank", "prompt": "Arrange: 'My brother is tall'",
         "correct_answer": "Mi hermano es alto",
         "word_bank": ["Mi", "hermano", "es", "alto", "bajo", "hermana", "grande"]},
    ])
    _add_lesson(db, skill_id, 2, "Grandparents & Extended", 1, [
        {"type": "multiple_choice", "prompt": "What is 'abuelo'?",
         "correct_answer": "Grandfather", "options": ["Grandmother", "Grandfather", "Uncle", "Cousin"],
         "explanation": "'Abuelo' = grandfather, 'Abuela' = grandmother."},
        {"type": "match_pairs", "prompt": "Match extended family",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Abuelo", "right": "Grandfather"},
             {"left": "Abuela", "right": "Grandmother"},
             {"left": "Tío", "right": "Uncle"},
             {"left": "Primo", "right": "Cousin"},
         ]},
        {"type": "fill_blank", "prompt": "Mi _____ tiene ochenta años. (My grandfather is eighty.)",
         "correct_answer": "abuelo"},
        {"type": "word_bank", "prompt": "Arrange: 'My grandmother is kind'",
         "correct_answer": "Mi abuela es amable",
         "word_bank": ["Mi", "abuela", "es", "amable", "simpática", "abuelo", "alta"]},
        {"type": "type_answer", "prompt": "How do you say 'Uncle' in Spanish?",
         "correct_answer": "Tío"},
    ])
    _add_lesson(db, skill_id, 3, "Describing Family", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'My family is big'?",
         "correct_answer": "Mi familia es grande", "options": ["Mi familia es grande", "Mi familia es pequeña", "Mi hermano es grande", "Mis padres son altos"]},
        {"type": "word_bank", "prompt": "Arrange: 'I have two brothers'",
         "correct_answer": "Tengo dos hermanos",
         "word_bank": ["Tengo", "dos", "hermanos", "tres", "hermanas", "uno", "cuatro"]},
        {"type": "fill_blank", "prompt": "Tengo una _____. (I have one sister.)",
         "correct_answer": "hermana"},
        {"type": "type_answer", "prompt": "How do you say 'My parents are kind'?",
         "correct_answer": "Mis padres son amables"},
        {"type": "match_pairs", "prompt": "Match possessives",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Mi madre", "right": "My mother"},
             {"left": "Tu padre", "right": "Your father"},
             {"left": "Mis hermanos", "right": "My brothers"},
             {"left": "Su abuela", "right": "His/her grandmother"},
         ]},
    ])


def _make_numbers_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Numbers 1-5", 1, [
        {"type": "multiple_choice", "prompt": "What is 'tres'?",
         "correct_answer": "3", "options": ["1", "2", "3", "4"],
         "explanation": "Uno=1, Dos=2, Tres=3, Cuatro=4, Cinco=5"},
        {"type": "match_pairs", "prompt": "Match numbers to Spanish words",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Uno", "right": "1"},
             {"left": "Dos", "right": "2"},
             {"left": "Tres", "right": "3"},
             {"left": "Cuatro", "right": "4"},
         ]},
        {"type": "fill_blank", "prompt": "1, 2, 3, 4, _____ (five in Spanish)",
         "correct_answer": "cinco"},
        {"type": "word_bank", "prompt": "Arrange: 'I have three cats'",
         "correct_answer": "Tengo tres gatos",
         "word_bank": ["Tengo", "tres", "gatos", "dos", "perros", "cinco", "uno"]},
        {"type": "type_answer", "prompt": "How do you say 'Two dogs' in Spanish?",
         "correct_answer": "Dos perros"},
    ])
    _add_lesson(db, skill_id, 2, "Numbers 6-10", 1, [
        {"type": "multiple_choice", "prompt": "What is 'siete'?",
         "correct_answer": "7", "options": ["6", "7", "8", "9"]},
        {"type": "match_pairs", "prompt": "Match higher numbers",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Seis", "right": "6"},
             {"left": "Siete", "right": "7"},
             {"left": "Ocho", "right": "8"},
             {"left": "Diez", "right": "10"},
         ]},
        {"type": "fill_blank", "prompt": "6, 7, 8, _____, 10 (nine in Spanish)",
         "correct_answer": "nueve"},
        {"type": "word_bank", "prompt": "Arrange: 'I have ten books'",
         "correct_answer": "Tengo diez libros",
         "word_bank": ["Tengo", "diez", "libros", "ocho", "gatos", "siete", "nueve"]},
        {"type": "type_answer", "prompt": "How do you say 'Eight birds'?",
         "correct_answer": "Ocho pájaros"},
    ])
    _add_lesson(db, skill_id, 3, "Counting & Math", 2, [
        {"type": "multiple_choice", "prompt": "Tres + cuatro = ?",
         "correct_answer": "Siete", "options": ["Seis", "Siete", "Ocho", "Cinco"]},
        {"type": "word_bank", "prompt": "Arrange: 'She has five sisters'",
         "correct_answer": "Ella tiene cinco hermanas",
         "word_bank": ["Ella", "tiene", "cinco", "hermanas", "tres", "hermanos", "diez"]},
        {"type": "fill_blank", "prompt": "Tengo _____ años. (I am eight years old.)",
         "correct_answer": "ocho"},
        {"type": "type_answer", "prompt": "How many is 'nueve'?",
         "correct_answer": "9"},
        {"type": "match_pairs", "prompt": "Number review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Cinco", "right": "5"},
             {"left": "Seis", "right": "6"},
             {"left": "Nueve", "right": "9"},
             {"left": "Diez", "right": "10"},
         ]},
    ])


def _make_food_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "Fruits & Vegetables", 1, [
        {"type": "multiple_choice", "prompt": "What is 'la manzana'?",
         "correct_answer": "The apple", "options": ["The orange", "The apple", "The banana", "The grape"],
         "explanation": "'Manzana' = apple"},
        {"type": "multiple_choice", "prompt": "How do you say 'The bread'?",
         "correct_answer": "El pan", "options": ["El agua", "El pan", "La leche", "El arroz"]},
        {"type": "match_pairs", "prompt": "Match food items",
         "correct_answer": "matched",
         "pairs": [
             {"left": "La manzana", "right": "The apple"},
             {"left": "El pan", "right": "The bread"},
             {"left": "El agua", "right": "The water"},
             {"left": "La leche", "right": "The milk"},
         ]},
        {"type": "fill_blank", "prompt": "Quiero _____. (I want water.)",
         "correct_answer": "agua"},
        {"type": "word_bank", "prompt": "Arrange: 'The apple is red and sweet'",
         "correct_answer": "La manzana es roja y dulce",
         "word_bank": ["La", "manzana", "es", "roja", "y", "dulce", "amarga", "grande"]},
    ])
    _add_lesson(db, skill_id, 2, "Drinks & Staples", 1, [
        {"type": "multiple_choice", "prompt": "What is 'el arroz'?",
         "correct_answer": "Rice", "options": ["Bread", "Rice", "Milk", "Chicken"]},
        {"type": "match_pairs", "prompt": "Match drinks",
         "correct_answer": "matched",
         "pairs": [
             {"left": "El agua", "right": "Water"},
             {"left": "La leche", "right": "Milk"},
             {"left": "El jugo", "right": "Juice"},
             {"left": "El café", "right": "Coffee"},
         ]},
        {"type": "fill_blank", "prompt": "Me gusta el _____. (I like coffee.)",
         "correct_answer": "café"},
        {"type": "word_bank", "prompt": "Arrange: 'I drink water every day'",
         "correct_answer": "Bebo agua todos los días",
         "word_bank": ["Bebo", "agua", "todos", "los", "días", "leche", "siempre"]},
        {"type": "type_answer", "prompt": "How do you say 'Juice' in Spanish?",
         "correct_answer": "Jugo"},
    ])
    _add_lesson(db, skill_id, 3, "Ordering Food", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'I want chicken'?",
         "correct_answer": "Quiero pollo", "options": ["Quiero pollo", "Me gusta pollo", "Tengo pollo", "Como pollo"]},
        {"type": "word_bank", "prompt": "Arrange: 'I would like bread and water please'",
         "correct_answer": "Quiero pan y agua por favor",
         "word_bank": ["Quiero", "pan", "y", "agua", "por", "favor", "leche", "arroz"]},
        {"type": "fill_blank", "prompt": "¿Qué _____ tomar? (What would you like to drink?)",
         "correct_answer": "quieres"},
        {"type": "type_answer", "prompt": "How do you say 'The bill, please'?",
         "correct_answer": "La cuenta, por favor"},
        {"type": "match_pairs", "prompt": "Match food phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Quiero...", "right": "I want..."},
             {"left": "Me gusta...", "right": "I like..."},
             {"left": "No me gusta...", "right": "I don't like..."},
             {"left": "La cuenta", "right": "The bill"},
         ]},
    ])


def _make_restaurant_lessons(db, skill_id):
    _add_lesson(db, skill_id, 1, "At the Restaurant", 1, [
        {"type": "multiple_choice", "prompt": "How do you ask 'What would you recommend?'",
         "correct_answer": "¿Qué recomienda usted?",
         "options": ["¿Qué recomienda usted?", "¿Cuánto cuesta?", "La cuenta, por favor", "¿Dónde está?"]},
        {"type": "match_pairs", "prompt": "Match restaurant phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Una mesa para dos", "right": "A table for two"},
             {"left": "La carta", "right": "The menu"},
             {"left": "El mesero", "right": "The waiter"},
             {"left": "La propina", "right": "The tip"},
         ]},
        {"type": "fill_blank", "prompt": "¿Tienen _____ vegetarianos? (Do you have vegetarian options?)",
         "correct_answer": "opciones"},
        {"type": "word_bank", "prompt": "Arrange: 'A table for two, please'",
         "correct_answer": "Una mesa para dos por favor",
         "word_bank": ["Una", "mesa", "para", "dos", "por", "favor", "tres", "cuatro"]},
        {"type": "type_answer", "prompt": "How do you say 'The menu, please'?",
         "correct_answer": "La carta, por favor"},
    ])
    _add_lesson(db, skill_id, 2, "Ordering & Paying", 1, [
        {"type": "multiple_choice", "prompt": "How do you say 'How much does it cost?'",
         "correct_answer": "¿Cuánto cuesta?",
         "options": ["¿Cómo estás?", "¿Cuánto cuesta?", "¿Dónde está?", "¿Qué quieres?"]},
        {"type": "word_bank", "prompt": "Arrange: 'The chicken costs ten euros'",
         "correct_answer": "El pollo cuesta diez euros",
         "word_bank": ["El", "pollo", "cuesta", "diez", "euros", "pan", "cinco"]},
        {"type": "fill_blank", "prompt": "¿Me puede traer _____? (Can you bring me the bill?)",
         "correct_answer": "la cuenta"},
        {"type": "type_answer", "prompt": "How do you say 'Is service included?'",
         "correct_answer": "¿Está incluido el servicio?"},
        {"type": "match_pairs", "prompt": "Match payment phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "¿Cuánto cuesta?", "right": "How much does it cost?"},
             {"left": "La cuenta", "right": "The bill"},
             {"left": "La propina", "right": "The tip"},
             {"left": "En efectivo", "right": "In cash"},
         ]},
    ])
    _add_lesson(db, skill_id, 3, "Food Preferences", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'I am vegetarian'?",
         "correct_answer": "Soy vegetariano",
         "options": ["Soy vegetariano", "Como carne", "Me gusta el pollo", "Tengo hambre"]},
        {"type": "word_bank", "prompt": "Arrange: 'I am allergic to milk'",
         "correct_answer": "Soy alérgico a la leche",
         "word_bank": ["Soy", "alérgico", "a", "la", "leche", "el", "pan", "agua"]},
        {"type": "fill_blank", "prompt": "Tengo _____. (I am hungry.)",
         "correct_answer": "hambre"},
        {"type": "type_answer", "prompt": "How do you say 'The food is delicious'?",
         "correct_answer": "La comida es deliciosa"},
        {"type": "match_pairs", "prompt": "Match food preferences",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Tengo hambre", "right": "I am hungry"},
             {"left": "Tengo sed", "right": "I am thirsty"},
             {"left": "Está delicioso", "right": "It is delicious"},
             {"left": "No me gusta", "right": "I don't like it"},
         ]},
    ])


def _make_checkpoint_lesson(db, skill_id, unit_num):
    prompts = {
        1: [
            {"type": "multiple_choice", "prompt": "How do you say 'Hello'?",
             "correct_answer": "Hola", "options": ["Hola", "Adiós", "Gracias", "Azul"]},
            {"type": "multiple_choice", "prompt": "What color is 'rojo'?",
             "correct_answer": "Red", "options": ["Blue", "Green", "Red", "Yellow"]},
            {"type": "word_bank", "prompt": "Arrange: 'The black dog is big'",
             "correct_answer": "El perro negro es grande",
             "word_bank": ["El", "perro", "negro", "es", "grande", "pequeño", "gato"]},
            {"type": "fill_blank", "prompt": "Buenos _____ means good morning.",
             "correct_answer": "días"},
            {"type": "match_pairs", "prompt": "Unit 1 Review",
             "correct_answer": "matched",
             "pairs": [
                 {"left": "Hola", "right": "Hello"},
                 {"left": "Rojo", "right": "Red"},
                 {"left": "El gato", "right": "The cat"},
                 {"left": "Gracias", "right": "Thank you"},
             ]},
        ],
        2: [
            {"type": "multiple_choice", "prompt": "How do you say 'Mother'?",
             "correct_answer": "Madre", "options": ["Padre", "Madre", "Hermano", "Abuelo"]},
            {"type": "multiple_choice", "prompt": "What is 'cinco'?",
             "correct_answer": "5", "options": ["3", "4", "5", "6"]},
            {"type": "word_bank", "prompt": "Arrange: 'My grandmother has two cats'",
             "correct_answer": "Mi abuela tiene dos gatos",
             "word_bank": ["Mi", "abuela", "tiene", "dos", "gatos", "tres", "perros"]},
            {"type": "fill_blank", "prompt": "Mi _____ tiene ochenta años. (grandfather)",
             "correct_answer": "abuelo"},
            {"type": "type_answer", "prompt": "How do you say '7' in Spanish?",
             "correct_answer": "Siete"},
        ],
        3: [
            {"type": "multiple_choice", "prompt": "What is 'el arroz'?",
             "correct_answer": "Rice", "options": ["Bread", "Rice", "Chicken", "Apple"]},
            {"type": "multiple_choice", "prompt": "How do you say 'The bill, please'?",
             "correct_answer": "La cuenta, por favor",
             "options": ["Quiero agua", "La cuenta, por favor", "¿Cuánto cuesta?", "Me gusta"]},
            {"type": "word_bank", "prompt": "Arrange: 'I want bread and water'",
             "correct_answer": "Quiero pan y agua",
             "word_bank": ["Quiero", "pan", "y", "agua", "leche", "arroz", "pollo"]},
            {"type": "fill_blank", "prompt": "Tengo _____. (I am hungry.)",
             "correct_answer": "hambre"},
            {"type": "match_pairs", "prompt": "Unit 3 Review",
             "correct_answer": "matched",
             "pairs": [
                 {"left": "El pan", "right": "The bread"},
                 {"left": "El agua", "right": "The water"},
                 {"left": "La cuenta", "right": "The bill"},
                 {"left": "Quiero...", "right": "I want..."},
             ]},
        ],
    }
    _add_lesson(db, skill_id, 1, f"Unit {unit_num} Checkpoint", 2, prompts[unit_num])


# ────────────────────────────────────────────────────────────
# French Course Builder 🇫🇷
# ────────────────────────────────────────────────────────────

def _make_french_course(db, course_id):
    # Unit 1 — Basics
    unit1 = models.Unit(
        course_id=course_id,
        title="Unit 1: Salutations & Animaux",
        description="Learn essential French greetings and pet vocabulary.",
        order_index=1,
        color="#1CB0F6",
        guidebook_text="""## Unit 1 Guide — French Basics

**Key Greetings:**
- Bonjour → Hello / Good morning
- Salut → Hi / Bye (informal)
- Merci → Thank you
- Au revoir → Goodbye
- S'il vous plaît → Please

**Pronunciation Tip:** In French, the final consonants are often silent (e.g. "chat" sounds like "sha").
""",
    )
    db.add(unit1)
    db.flush()

    # Skill 1: Greetings
    s1 = models.Skill(unit_id=unit1.id, title="Greetings", icon_emoji="👋", order_index=1, xp_per_lesson=10, total_lessons=2)
    db.add(s1)
    db.flush()
    _add_lesson(db, s1.id, 1, "Hello & Thank You", 1, [
        {"type": "multiple_choice", "prompt": "What does 'Bonjour' mean?", "correct_answer": "Hello", "options": ["Hello", "Goodbye", "Please", "Thank you"], "explanation": "'Bonjour' means good day or hello in French."},
        {"type": "multiple_choice", "prompt": "How do you say 'Thank you' in French?", "correct_answer": "Merci", "options": ["Bonjour", "Merci", "Salut", "Pardon"], "explanation": "'Merci' means thank you."},
        {"type": "word_bank", "prompt": "Arrange: 'Hello, thank you!' in French", "correct_answer": "Bonjour merci", "word_bank": ["Bonjour", "merci", "salut", "s'il", "vous", "plaît"]},
        {"type": "fill_blank", "prompt": "_____ means 'Goodbye' in French. (Au r_____ )", "correct_answer": "Au revoir"},
        {"type": "type_answer", "prompt": "How do you say 'Hi' (informal) in French?", "correct_answer": "Salut"},
    ])
    _add_lesson(db, s1.id, 2, "Politeness", 1, [
        {"type": "multiple_choice", "prompt": "What does 'S'il vous plaît' mean?", "correct_answer": "Please", "options": ["Please", "Thank you", "Excuse me", "Good night"]},
        {"type": "match_pairs", "prompt": "Match French greetings", "correct_answer": "matched", "pairs": [
            {"left": "Bonjour", "right": "Hello"},
            {"left": "Merci", "right": "Thank you"},
            {"left": "Salut", "right": "Hi"},
            {"left": "Au revoir", "right": "Goodbye"},
        ]},
        {"type": "word_bank", "prompt": "Arrange: 'Yes, please' in French", "correct_answer": "Oui s'il vous plaît", "word_bank": ["Oui", "s'il", "vous", "plaît", "non", "merci"]},
        {"type": "fill_blank", "prompt": "Merci _____ means 'Thank you very much'.", "correct_answer": "beaucoup"},
        {"type": "type_answer", "prompt": "How do you say 'Yes' in French?", "correct_answer": "Oui"},
    ])

    # Skill 2: Animals
    s2 = models.Skill(unit_id=unit1.id, title="Animals", icon_emoji="🐱", order_index=2, xp_per_lesson=10, total_lessons=2)
    db.add(s2)
    db.flush()
    _add_lesson(db, s2.id, 1, "Pets", 1, [
        {"type": "multiple_choice", "prompt": "What does 'Le chat' mean?", "correct_answer": "The cat", "options": ["The cat", "The dog", "The bird", "The horse"]},
        {"type": "multiple_choice", "prompt": "How do you say 'The dog' in French?", "correct_answer": "Le chien", "options": ["Le chat", "Le chien", "L'oiseau", "Le cheval"]},
        {"type": "word_bank", "prompt": "Arrange: 'The black cat' in French", "correct_answer": "Le chat noir", "word_bank": ["Le", "chat", "noir", "blanc", "chien", "rouge"]},
        {"type": "fill_blank", "prompt": "Le _____ aboie. (The dog barks.)", "correct_answer": "chien"},
        {"type": "match_pairs", "prompt": "Match French animals", "correct_answer": "matched", "pairs": [
            {"left": "Le chat", "right": "The cat"},
            {"left": "Le chien", "right": "The dog"},
            {"left": "L'oiseau", "right": "The bird"},
            {"left": "Le cheval", "right": "The horse"},
        ]},
    ])
    _add_lesson(db, s2.id, 2, "Colors & Animals", 1, [
        {"type": "multiple_choice", "prompt": "What color is 'rouge' in French?", "correct_answer": "Red", "options": ["Red", "Blue", "Green", "Yellow"]},
        {"type": "word_bank", "prompt": "Arrange: 'The bird is blue'", "correct_answer": "L'oiseau est bleu", "word_bank": ["L'oiseau", "est", "bleu", "vert", "le", "chat"]},
        {"type": "fill_blank", "prompt": "Le chat est _____. (The cat is white.)", "correct_answer": "blanc"},
        {"type": "type_answer", "prompt": "How do you say 'Green' in French?", "correct_answer": "Vert"},
        {"type": "match_pairs", "prompt": "Match French colors", "correct_answer": "matched", "pairs": [
            {"left": "Rouge", "right": "Red"},
            {"left": "Bleu", "right": "Blue"},
            {"left": "Vert", "right": "Green"},
            {"left": "Jaune", "right": "Yellow"},
        ]},
    ])

    # Checkpoint
    cp = models.Skill(unit_id=unit1.id, title="Checkpoint", icon_emoji="⭐", order_index=3, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp)
    db.flush()
    _add_lesson(db, cp.id, 1, "French Unit 1 Review", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'Goodbye' in French?", "correct_answer": "Au revoir", "options": ["Bonjour", "Au revoir", "Merci", "Salut"]},
        {"type": "word_bank", "prompt": "Arrange: 'A black dog'", "correct_answer": "Un chien noir", "word_bank": ["Un", "chien", "noir", "chat", "blanc"]},
        {"type": "match_pairs", "prompt": "Review French Basics", "correct_answer": "matched", "pairs": [
            {"left": "Bonjour", "right": "Hello"},
            {"left": "Le chat", "right": "The cat"},
            {"left": "Merci", "right": "Thank you"},
            {"left": "Bleu", "right": "Blue"},
        ]},
        {"type": "fill_blank", "prompt": "S'il vous _____. (Please)", "correct_answer": "plaît"},
        {"type": "type_answer", "prompt": "How do you say 'The bird' in French?", "correct_answer": "L'oiseau"},
    ])

    # Unit 2 — Food & Café
    unit2 = models.Unit(
        course_id=course_id,
        title="Unit 2: Nourriture & Café",
        description="Order croissants and coffee at a Parisian café.",
        order_index=2,
        color="#FF9600",
        guidebook_text="""## Unit 2 Guide — Food & Café

**Key Vocabulary:**
- Le croissant → The croissant
- Le café → The coffee
- Le pain → The bread
- L'eau → The water
- L'addition → The bill
""",
    )
    db.add(unit2)
    db.flush()

    s3 = models.Skill(unit_id=unit2.id, title="Food & Café", icon_emoji="🥐", order_index=1, xp_per_lesson=12, total_lessons=2)
    db.add(s3)
    db.flush()
    _add_lesson(db, s3.id, 1, "At the Bakery", 1, [
        {"type": "multiple_choice", "prompt": "What is 'le pain' in French?", "correct_answer": "Bread", "options": ["Bread", "Croissant", "Water", "Coffee"]},
        {"type": "word_bank", "prompt": "Arrange: 'A croissant, please'", "correct_answer": "Un croissant s'il vous plaît", "word_bank": ["Un", "croissant", "s'il", "vous", "plaît", "café", "pain"]},
        {"type": "match_pairs", "prompt": "Match French café words", "correct_answer": "matched", "pairs": [
            {"left": "Le café", "right": "Coffee"},
            {"left": "Le croissant", "right": "Croissant"},
            {"left": "Le pain", "right": "Bread"},
            {"left": "L'eau", "right": "Water"},
        ]},
        {"type": "fill_blank", "prompt": "Je voudrais de l'_____. (I would like water.)", "correct_answer": "eau"},
        {"type": "type_answer", "prompt": "How do you say 'The bill, please' in French?", "correct_answer": "L'addition s'il vous plaît"},
    ])
    _add_lesson(db, s3.id, 2, "Numbers 1-5", 1, [
        {"type": "multiple_choice", "prompt": "What is 'trois' in French?", "correct_answer": "3", "options": ["1", "2", "3", "4"]},
        {"type": "match_pairs", "prompt": "Match French numbers", "correct_answer": "matched", "pairs": [
            {"left": "Un", "right": "1"},
            {"left": "Deux", "right": "2"},
            {"left": "Trois", "right": "3"},
            {"left": "Quatre", "right": "4"},
        ]},
        {"type": "fill_blank", "prompt": "Un, deux, trois, quatre, _____ (5 in French)", "correct_answer": "cinq"},
        {"type": "word_bank", "prompt": "Arrange: 'Two coffees, please'", "correct_answer": "Deux cafés s'il vous plaît", "word_bank": ["Deux", "cafés", "s'il", "vous", "plaît", "un", "trois"]},
        {"type": "type_answer", "prompt": "How do you say 'Three croissants' in French?", "correct_answer": "Trois croissants"},
    ])

    # Unit 3 — Famille & Couleurs
    unit3 = models.Unit(
        course_id=course_id,
        title="Unit 3: Famille & Couleurs",
        description="Talk about your family and describe colors in French.",
        order_index=3,
        color="#58CC02",
        guidebook_text="""## Unit 3 Guide — Family & Colors

**Family Vocabulary:**
- La mère → The mother
- Le père → The father
- Le frère → The brother
- La sœur → The sister
- Le grand-père → The grandfather
- La grand-mère → The grandmother

**Colors:**
- Rouge → Red
- Bleu → Blue
- Vert → Green
- Jaune → Yellow
- Blanc → White
- Noir → Black

**Grammar Tip:** In French, adjectives agree in gender and number with the noun they describe.
""",
    )
    db.add(unit3)
    db.flush()

    # Skill: Family
    s4 = models.Skill(unit_id=unit3.id, title="Family", icon_emoji="👨‍👩‍👧", order_index=1, xp_per_lesson=12, total_lessons=3)
    db.add(s4)
    db.flush()
    _add_lesson(db, s4.id, 1, "Parents & Siblings", 1, [
        {"type": "multiple_choice", "prompt": "What does 'la mère' mean in French?",
         "correct_answer": "The mother", "options": ["The mother", "The father", "The sister", "The brother"],
         "explanation": "'La mère' = the mother. 'Le père' = the father."},
        {"type": "multiple_choice", "prompt": "How do you say 'The brother' in French?",
         "correct_answer": "Le frère", "options": ["La sœur", "Le frère", "Le père", "La mère"],
         "explanation": "'Frère' = brother. 'Sœur' = sister."},
        {"type": "match_pairs", "prompt": "Match French family members",
         "correct_answer": "matched",
         "pairs": [
             {"left": "La mère", "right": "The mother"},
             {"left": "Le père", "right": "The father"},
             {"left": "Le frère", "right": "The brother"},
             {"left": "La sœur", "right": "The sister"},
         ]},
        {"type": "fill_blank", "prompt": "Ma _____ s'appelle Claire. (My mother's name is Claire.)",
         "correct_answer": "mère"},
        {"type": "word_bank", "prompt": "Arrange: 'My brother is tall' in French",
         "correct_answer": "Mon frère est grand",
         "word_bank": ["Mon", "frère", "est", "grand", "petit", "sœur", "père"]},
    ])
    _add_lesson(db, s4.id, 2, "Grandparents & Extended", 1, [
        {"type": "multiple_choice", "prompt": "What is 'le grand-père' in French?",
         "correct_answer": "The grandfather", "options": ["The grandmother", "The grandfather", "The uncle", "The cousin"],
         "explanation": "'Grand-père' = grandfather, 'grand-mère' = grandmother."},
        {"type": "match_pairs", "prompt": "Match extended family in French",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Le grand-père", "right": "The grandfather"},
             {"left": "La grand-mère", "right": "The grandmother"},
             {"left": "L'oncle", "right": "The uncle"},
             {"left": "Le cousin", "right": "The cousin"},
         ]},
        {"type": "fill_blank", "prompt": "Mon _____ a quatre-vingts ans. (My grandfather is eighty.)",
         "correct_answer": "grand-père"},
        {"type": "word_bank", "prompt": "Arrange: 'My grandmother is kind'",
         "correct_answer": "Ma grand-mère est gentille",
         "word_bank": ["Ma", "grand-mère", "est", "gentille", "sympa", "grand-père", "grande"]},
        {"type": "type_answer", "prompt": "How do you say 'The uncle' in French?",
         "correct_answer": "L'oncle"},
    ])
    _add_lesson(db, s4.id, 3, "Describing Family", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'My family is big' in French?",
         "correct_answer": "Ma famille est grande",
         "options": ["Ma famille est grande", "Ma famille est petite", "Mon frère est grand", "Mes parents sont grands"]},
        {"type": "word_bank", "prompt": "Arrange: 'I have two brothers'",
         "correct_answer": "J'ai deux frères",
         "word_bank": ["J'ai", "deux", "frères", "trois", "sœurs", "un", "quatre"]},
        {"type": "fill_blank", "prompt": "J'ai une _____. (I have one sister.)",
         "correct_answer": "sœur"},
        {"type": "type_answer", "prompt": "How do you say 'My parents are kind' in French?",
         "correct_answer": "Mes parents sont gentils"},
        {"type": "match_pairs", "prompt": "Match French possessives",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Ma mère", "right": "My mother"},
             {"left": "Ton père", "right": "Your father"},
             {"left": "Mes frères", "right": "My brothers"},
             {"left": "Sa grand-mère", "right": "His/her grandmother"},
         ]},
    ])

    # Skill: Colors
    s5 = models.Skill(unit_id=unit3.id, title="Colors", icon_emoji="🎨", order_index=2, xp_per_lesson=12, total_lessons=3)
    db.add(s5)
    db.flush()
    _add_lesson(db, s5.id, 1, "Basic Colors", 1, [
        {"type": "multiple_choice", "prompt": "What does 'rouge' mean in French?",
         "correct_answer": "Red", "options": ["Red", "Blue", "Green", "Yellow"],
         "explanation": "'Rouge' means red in French."},
        {"type": "multiple_choice", "prompt": "How do you say 'Blue' in French?",
         "correct_answer": "Bleu", "options": ["Rouge", "Bleu", "Vert", "Jaune"],
         "explanation": "'Bleu' means blue."},
        {"type": "match_pairs", "prompt": "Match colors to French",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Rouge", "right": "Red"},
             {"left": "Bleu", "right": "Blue"},
             {"left": "Vert", "right": "Green"},
             {"left": "Jaune", "right": "Yellow"},
         ]},
        {"type": "fill_blank", "prompt": "Le ciel est _____. (The sky is blue.)",
         "correct_answer": "bleu"},
        {"type": "word_bank", "prompt": "Arrange: 'The apple is red'",
         "correct_answer": "La pomme est rouge",
         "word_bank": ["La", "pomme", "est", "rouge", "bleu", "grande", "verte"]},
    ])
    _add_lesson(db, s5.id, 2, "More Colors", 1, [
        {"type": "multiple_choice", "prompt": "What is 'blanc' in French?",
         "correct_answer": "White", "options": ["Black", "White", "Purple", "Orange"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Black' in French?",
         "correct_answer": "Noir", "options": ["Blanc", "Noir", "Orange", "Violet"]},
        {"type": "match_pairs", "prompt": "Match more French colors",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Blanc", "right": "White"},
             {"left": "Noir", "right": "Black"},
             {"left": "Orange", "right": "Orange"},
             {"left": "Violet", "right": "Purple"},
         ]},
        {"type": "fill_blank", "prompt": "La nuit est _____. (The night is black.)",
         "correct_answer": "noire"},
        {"type": "type_answer", "prompt": "How do you say 'Orange' in French?",
         "correct_answer": "Orange"},
    ])
    _add_lesson(db, s5.id, 3, "Colors in Context", 2, [
        {"type": "word_bank", "prompt": "Arrange: 'The green bird is beautiful'",
         "correct_answer": "L'oiseau vert est beau",
         "word_bank": ["L'oiseau", "vert", "est", "beau", "laid", "rouge", "grand"]},
        {"type": "multiple_choice", "prompt": "L'oiseau est _____ (yellow) in French",
         "correct_answer": "jaune", "options": ["rouge", "bleu", "jaune", "vert"]},
        {"type": "fill_blank", "prompt": "L'herbe est _____. (The grass is green.)",
         "correct_answer": "verte"},
        {"type": "type_answer", "prompt": "What color is 'violet' in French?",
         "correct_answer": "Purple"},
        {"type": "match_pairs", "prompt": "Complete color review in French",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Rouge", "right": "Red"},
             {"left": "Bleu", "right": "Blue"},
             {"left": "Orange", "right": "Orange"},
             {"left": "Violet", "right": "Purple"},
         ]},
    ])

    # Checkpoint
    cp3 = models.Skill(unit_id=unit3.id, title="Checkpoint", icon_emoji="⭐", order_index=3, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp3)
    db.flush()
    _add_lesson(db, cp3.id, 1, "French Unit 3 Review", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'The mother' in French?",
         "correct_answer": "La mère", "options": ["Le père", "La mère", "Le frère", "La sœur"]},
        {"type": "multiple_choice", "prompt": "What color is 'rouge'?",
         "correct_answer": "Red", "options": ["Blue", "Green", "Red", "Yellow"]},
        {"type": "word_bank", "prompt": "Arrange: 'My sister has a black cat'",
         "correct_answer": "Ma sœur a un chat noir",
         "word_bank": ["Ma", "sœur", "a", "un", "chat", "noir", "blanc", "frère"]},
        {"type": "fill_blank", "prompt": "Le ciel est _____. (The sky is blue.)",
         "correct_answer": "bleu"},
        {"type": "match_pairs", "prompt": "French Unit 3 Final Review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "La mère", "right": "The mother"},
             {"left": "Rouge", "right": "Red"},
             {"left": "Le frère", "right": "The brother"},
             {"left": "Vert", "right": "Green"},
         ]},
    ])


# ────────────────────────────────────────────────────────────
# German Course Builder 🇩🇪
# ────────────────────────────────────────────────────────────

def _make_german_course(db, course_id):
    # Unit 1 — Grundlagen
    unit1 = models.Unit(
        course_id=course_id,
        title="Unit 1: Grundlagen",
        description="Learn fundamental German greetings, pets, and colors.",
        order_index=1,
        color="#58CC02",
        guidebook_text="""## Unit 1 Guide — German Basics

**Key Greetings:**
- Hallo → Hello
- Guten Morgen → Good morning
- Danke → Thank you
- Bitte → Please / You're welcome
- Tschüss → Bye

**Grammar Tip:** German nouns are capitalized! (e.g. "Der Hund", "Die Katze").
""",
    )
    db.add(unit1)
    db.flush()

    s1 = models.Skill(unit_id=unit1.id, title="Greetings", icon_emoji="👋", order_index=1, xp_per_lesson=10, total_lessons=2)
    db.add(s1)
    db.flush()
    _add_lesson(db, s1.id, 1, "Hello & Bye", 1, [
        {"type": "multiple_choice", "prompt": "What does 'Hallo' mean in German?", "correct_answer": "Hello", "options": ["Hello", "Goodbye", "Please", "Thanks"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Thank you' in German?", "correct_answer": "Danke", "options": ["Hallo", "Danke", "Bitte", "Tschüss"]},
        {"type": "word_bank", "prompt": "Arrange: 'Good morning, thank you!' in German", "correct_answer": "Guten Morgen danke", "word_bank": ["Guten", "Morgen", "danke", "bitte", "Hallo", "Tschüss"]},
        {"type": "fill_blank", "prompt": "Guten _____ means Good Day.", "correct_answer": "Tag"},
        {"type": "type_answer", "prompt": "How do you say 'Bye' in German?", "correct_answer": "Tschüss"},
    ])
    _add_lesson(db, s1.id, 2, "Animals & Colors", 1, [
        {"type": "multiple_choice", "prompt": "What is 'Der Hund' in German?", "correct_answer": "The dog", "options": ["The dog", "The cat", "The horse", "The bird"]},
        {"type": "multiple_choice", "prompt": "How do you say 'The cat' in German?", "correct_answer": "Die Katze", "options": ["Der Hund", "Die Katze", "Das Pferd", "Der Vogel"]},
        {"type": "match_pairs", "prompt": "Match German words", "correct_answer": "matched", "pairs": [
            {"left": "Der Hund", "right": "The dog"},
            {"left": "Die Katze", "right": "The cat"},
            {"left": "Rot", "right": "Red"},
            {"left": "Blau", "right": "Blue"},
        ]},
        {"type": "word_bank", "prompt": "Arrange: 'The dog is big'", "correct_answer": "Der Hund ist groß", "word_bank": ["Der", "Hund", "ist", "groß", "klein", "die", "Katze"]},
        {"type": "fill_blank", "prompt": "Die Katze ist _____. (The cat is black.)", "correct_answer": "schwarz"},
    ])

    # Checkpoint
    cp = models.Skill(unit_id=unit1.id, title="Checkpoint", icon_emoji="⭐", order_index=2, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp)
    db.flush()
    _add_lesson(db, cp.id, 1, "German Unit 1 Review", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'Please' in German?", "correct_answer": "Bitte", "options": ["Danke", "Bitte", "Hallo", "Tschüss"]},
        {"type": "word_bank", "prompt": "Arrange: 'The red bird'", "correct_answer": "Der rote Vogel", "word_bank": ["Der", "rote", "Vogel", "Katze", "Hund"]},
        {"type": "match_pairs", "prompt": "German Review", "correct_answer": "matched", "pairs": [
            {"left": "Hallo", "right": "Hello"},
            {"left": "Der Hund", "right": "The dog"},
            {"left": "Danke", "right": "Thank you"},
            {"left": "Grün", "right": "Green"},
        ]},
        {"type": "fill_blank", "prompt": "Auf _____ means Goodbye.", "correct_answer": "Wiedersehen"},
        {"type": "type_answer", "prompt": "How do you say 'Cat' in German?", "correct_answer": "Katze"},
    ])

    # Unit 2 — Food & Numbers
    unit2 = models.Unit(
        course_id=course_id,
        title="Unit 2: Essen & Zahlen",
        description="Order German food and learn counting 1 to 5.",
        order_index=2,
        color="#FF9600",
        guidebook_text="""## Unit 2 Guide — Food & Numbers

**Key Vocabulary:**
- Der Apfel → The apple
- Das Brot → The bread
- Das Wasser → The water
- Der Kaffee → The coffee
- Eins, Zwei, Drei, Vier, Fünf → 1, 2, 3, 4, 5
""",
    )
    db.add(unit2)
    db.flush()

    s2 = models.Skill(unit_id=unit2.id, title="Food & Drinks", icon_emoji="🥨", order_index=1, xp_per_lesson=12, total_lessons=2)
    db.add(s2)
    db.flush()
    _add_lesson(db, s2.id, 1, "Food Items", 1, [
        {"type": "multiple_choice", "prompt": "What is 'Das Brot' in German?", "correct_answer": "Bread", "options": ["Bread", "Apple", "Water", "Coffee"]},
        {"type": "match_pairs", "prompt": "Match German food", "correct_answer": "matched", "pairs": [
            {"left": "Der Apfel", "right": "The apple"},
            {"left": "Das Brot", "right": "The bread"},
            {"left": "Das Wasser", "right": "The water"},
            {"left": "Der Kaffee", "right": "The coffee"},
        ]},
        {"type": "word_bank", "prompt": "Arrange: 'Bread and water, please'", "correct_answer": "Brot und Wasser bitte", "word_bank": ["Brot", "und", "Wasser", "bitte", "Kaffee", "Apfel"]},
        {"type": "fill_blank", "prompt": "Ich möchte _____. (I would like coffee.)", "correct_answer": "Kaffee"},
        {"type": "type_answer", "prompt": "How do you say 'The apple' in German?", "correct_answer": "Der Apfel"},
    ])
    _add_lesson(db, s2.id, 2, "Numbers 1-5", 1, [
        {"type": "multiple_choice", "prompt": "What is 'drei' in German?", "correct_answer": "3", "options": ["1", "2", "3", "4"]},
        {"type": "match_pairs", "prompt": "Match German numbers", "correct_answer": "matched", "pairs": [
            {"left": "Eins", "right": "1"},
            {"left": "Zwei", "right": "2"},
            {"left": "Drei", "right": "3"},
            {"left": "Vier", "right": "4"},
        ]},
        {"type": "fill_blank", "prompt": "Eins, zwei, drei, vier, _____ (5 in German)", "correct_answer": "fünf"},
        {"type": "word_bank", "prompt": "Arrange: 'Two apples, please'", "correct_answer": "Zwei Äpfel bitte", "word_bank": ["Zwei", "Äpfel", "bitte", "eins", "drei", "Brot"]},
        {"type": "type_answer", "prompt": "How do you say '1' in German?", "correct_answer": "Eins"},
    ])


# ────────────────────────────────────────────────────────────
# Japanese Course Builder 🇯🇵
# ────────────────────────────────────────────────────────────

def _make_japanese_course(db, course_id):
    # Unit 1 — Greetings & Basics
    unit1 = models.Unit(
        course_id=course_id,
        title="Unit 1: Greetings & Basics",
        description="Master essential Japanese greetings and everyday polite phrases.",
        order_index=1,
        color="#CE82FF",
        guidebook_text="""## Unit 1 Guide — Japanese Basics

**Key Greetings:**
- こんにちは (Konnichiwa) → Hello / Good afternoon
- ありがとう (Arigatou) → Thank you
- さようなら (Sayounara) → Goodbye
- はい (Hai) → Yes
- いいえ (Iie) → No

**Culture Tip:** Bowing (お辞儀 - Ojigi) is a common way to greet and show respect in Japan.
""",
    )
    db.add(unit1)
    db.flush()

    s1 = models.Skill(unit_id=unit1.id, title="Greetings", icon_emoji="👋", order_index=1, xp_per_lesson=10, total_lessons=2)
    db.add(s1)
    db.flush()
    _add_lesson(db, s1.id, 1, "Hello & Thanks", 1, [
        {"type": "multiple_choice", "prompt": "What does 'こんにちは (Konnichiwa)' mean?", "correct_answer": "Hello", "options": ["Hello", "Goodbye", "Thank you", "Yes"], "explanation": "Konnichiwa is the standard greeting in Japanese."},
        {"type": "multiple_choice", "prompt": "How do you say 'Thank you' in Japanese?", "correct_answer": "ありがとう (Arigatou)", "options": ["こんにちは", "ありがとう (Arigatou)", "さようなら", "はい"]},
        {"type": "word_bank", "prompt": "Arrange: 'Yes, thank you' in Japanese", "correct_answer": "はい ありがとう", "word_bank": ["はい", "ありがとう", "いいえ", "こんにちは", "さようなら"]},
        {"type": "fill_blank", "prompt": "さようなら (Sayo_____) means Goodbye.", "correct_answer": "unara"},
        {"type": "type_answer", "prompt": "How do you say 'Yes' in Japanese (Romaji)?", "correct_answer": "Hai"},
    ])
    _add_lesson(db, s1.id, 2, "Polite Phrases", 1, [
        {"type": "multiple_choice", "prompt": "What does 'いいえ (Iie)' mean?", "correct_answer": "No", "options": ["Yes", "No", "Please", "Excuse me"]},
        {"type": "match_pairs", "prompt": "Match Japanese greetings", "correct_answer": "matched", "pairs": [
            {"left": "こんにちは", "right": "Hello"},
            {"left": "ありがとう", "right": "Thank you"},
            {"left": "はい", "right": "Yes"},
            {"left": "いいえ", "right": "No"},
        ]},
        {"type": "word_bank", "prompt": "Arrange: 'Hello, goodbye'", "correct_answer": "こんにちは さようなら", "word_bank": ["こんにちは", "さようなら", "はい", "ありがとう"]},
        {"type": "fill_blank", "prompt": "ありが_____ means Thank you.", "correct_answer": "とう"},
        {"type": "type_answer", "prompt": "How do you say 'No' in Japanese (Romaji)?", "correct_answer": "Iie"},
    ])

    # Skill 2: Food & Drinks
    s2 = models.Skill(unit_id=unit1.id, title="Food & Drinks", icon_emoji="🍣", order_index=2, xp_per_lesson=12, total_lessons=2)
    db.add(s2)
    db.flush()
    _add_lesson(db, s2.id, 1, "Sushi & Ramen", 1, [
        {"type": "multiple_choice", "prompt": "What is 'すし (Sushi)'?", "correct_answer": "Sushi", "options": ["Sushi", "Ramen", "Water", "Tea"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Water' in Japanese?", "correct_answer": "みず (Mizu)", "options": ["すし", "みず (Mizu)", "おちゃ", "らーめん"]},
        {"type": "match_pairs", "prompt": "Match Japanese food words", "correct_answer": "matched", "pairs": [
            {"left": "すし", "right": "Sushi"},
            {"left": "らーめん", "right": "Ramen"},
            {"left": "みず", "right": "Water"},
            {"left": "おちゃ", "right": "Green Tea"},
        ]},
        {"type": "word_bank", "prompt": "Arrange: 'Sushi and Green Tea'", "correct_answer": "すし と おちゃ", "word_bank": ["すし", "と", "おちゃ", "みず", "らーめん"]},
        {"type": "fill_blank", "prompt": "お_____ (Green tea)", "correct_answer": "ちゃ"},
    ])
    _add_lesson(db, s2.id, 2, "Numbers 1-5", 1, [
        {"type": "multiple_choice", "prompt": "What is 'さん (San)' in Japanese?", "correct_answer": "3", "options": ["1", "2", "3", "4"]},
        {"type": "match_pairs", "prompt": "Match Japanese numbers", "correct_answer": "matched", "pairs": [
            {"left": "いち (Ichi)", "right": "1"},
            {"left": "に (Ni)", "right": "2"},
            {"left": "さん (San)", "right": "3"},
            {"left": "よん (Yon)", "right": "4"},
        ]},
        {"type": "fill_blank", "prompt": "いち, に, さん, よん, _____ (5 in Japanese)", "correct_answer": "ご"},
        {"type": "word_bank", "prompt": "Arrange: 'Two sushi'", "correct_answer": "に すし", "word_bank": ["に", "すし", "いち", "さん", "みず"]},
        {"type": "type_answer", "prompt": "What is '1' in Japanese (Romaji)?", "correct_answer": "Ichi"},
    ])

    # Checkpoint
    cp = models.Skill(unit_id=unit1.id, title="Checkpoint", icon_emoji="⭐", order_index=3, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp)
    db.flush()
    _add_lesson(db, cp.id, 1, "Japanese Unit 1 Review", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'Hello' in Japanese?", "correct_answer": "こんにちは", "options": ["こんにちは", "ありがとう", "さようなら", "みず"]},
        {"type": "word_bank", "prompt": "Arrange: 'Water and tea'", "correct_answer": "みず と おちゃ", "word_bank": ["みず", "と", "おちゃ", "すし", "はい"]},
        {"type": "match_pairs", "prompt": "Japanese Review", "correct_answer": "matched", "pairs": [
            {"left": "こんにちは", "right": "Hello"},
            {"left": "すし", "right": "Sushi"},
            {"left": "ありがとう", "right": "Thank you"},
            {"left": "みず", "right": "Water"},
        ]},
        {"type": "fill_blank", "prompt": "らー_____ (Ramen)", "correct_answer": "めん"},
        {"type": "type_answer", "prompt": "What is 'Thank you' in Japanese (Romaji)?", "correct_answer": "Arigatou"},
    ])


# ────────────────────────────────────────────────────────────
# Hindi Course Builder 🇮🇳
# ────────────────────────────────────────────────────────────

def _make_hindi_course(db, course_id):
    # ─── UNIT 1: BASICS (Mool Baatein) ───
    unit1 = models.Unit(
        course_id=course_id,
        title="Unit 1: Mool Baatein (Basics)",
        description="Start your Hindi journey with essential greetings and introductions.",
        order_index=1,
        color="#FF6B35",
        guidebook_text="""## Unit 1 Guide — Hindi Basics

**Key Greetings:**
- नमस्ते (Namaste) → Hello / Greetings
- धन्यवाद (Dhanyavaad) → Thank you
- कृपया (Kripaya) → Please
- हाँ (Haan) → Yes
- नहीं (Nahin) → No

**Pronunciation Tip:** Hindi uses the Devanagari script. Romanized pronunciations are shown in brackets.

**Grammar Tip:** Hindi verbs change based on the gender of the subject.
""",
    )
    db.add(unit1)
    db.flush()

    # Skill 1: Greetings
    s1 = models.Skill(unit_id=unit1.id, title="Greetings", icon_emoji="🙏", order_index=1, xp_per_lesson=10, total_lessons=3)
    db.add(s1)
    db.flush()
    _add_lesson(db, s1.id, 1, "Hello & Goodbye", 1, [
        {"type": "multiple_choice", "prompt": "What does 'नमस्ते (Namaste)' mean?",
         "correct_answer": "Hello", "options": ["Hello", "Goodbye", "Thank you", "Please"],
         "explanation": "'Namaste' is the most common Hindi greeting, used for both hello and goodbye."},
        {"type": "multiple_choice", "prompt": "How do you say 'Thank you' in Hindi?",
         "correct_answer": "धन्यवाद (Dhanyavaad)",
         "options": ["नमस्ते", "धन्यवाद (Dhanyavaad)", "कृपया", "हाँ"],
         "explanation": "'Dhanyavaad' means thank you in Hindi."},
        {"type": "word_bank", "prompt": "Arrange: 'Hello, thank you' in Hindi romanization",
         "correct_answer": "Namaste Dhanyavaad",
         "word_bank": ["Namaste", "Dhanyavaad", "Kripaya", "Haan", "Nahin"]},
        {"type": "fill_blank", "prompt": "_____ means 'Please' in Hindi. (K_____ya)",
         "correct_answer": "Kripaya",
         "explanation": "'Kripaya' is the polite way to say please in Hindi."},
        {"type": "type_answer", "prompt": "How do you say 'Yes' in Hindi (Romanized)?",
         "correct_answer": "Haan"},
    ])
    _add_lesson(db, s1.id, 2, "Polite Phrases", 1, [
        {"type": "multiple_choice", "prompt": "What does 'नहीं (Nahin)' mean?",
         "correct_answer": "No", "options": ["Yes", "No", "Please", "Hello"]},
        {"type": "match_pairs", "prompt": "Match Hindi greetings to meanings",
         "correct_answer": "matched",
         "pairs": [
             {"left": "नमस्ते", "right": "Hello"},
             {"left": "धन्यवाद", "right": "Thank you"},
             {"left": "हाँ", "right": "Yes"},
             {"left": "नहीं", "right": "No"},
         ]},
        {"type": "word_bank", "prompt": "Arrange: 'Yes, please' in Hindi (Romanized)",
         "correct_answer": "Haan Kripaya",
         "word_bank": ["Haan", "Kripaya", "Nahin", "Namaste", "Dhanyavaad"]},
        {"type": "fill_blank", "prompt": "धन्यवाद _____ means 'Thank you very much'. (bahut)",
         "correct_answer": "bahut"},
        {"type": "type_answer", "prompt": "How do you say 'No' in Hindi (Romanized)?",
         "correct_answer": "Nahin"},
    ])
    _add_lesson(db, s1.id, 3, "Introductions", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'My name is...' in Hindi?",
         "correct_answer": "Mera naam... hai",
         "options": ["Mera naam... hai", "Main... hoon", "Aap ka naam?", "Mujhe... pasand hai"],
         "explanation": "'Mera naam X hai' means 'My name is X'."},
        {"type": "word_bank", "prompt": "Arrange: 'I am from India' (Romanized)",
         "correct_answer": "Main India se hoon",
         "word_bank": ["Main", "India", "se", "hoon", "Bharat", "naam", "hai"]},
        {"type": "fill_blank", "prompt": "Aap ka _____ kya hai? (What is your name?)",
         "correct_answer": "naam"},
        {"type": "type_answer", "prompt": "How do you say 'Nice to meet you' in Hindi?",
         "correct_answer": "Aapse milke khushi hui"},
        {"type": "match_pairs", "prompt": "Match Hindi phrases to translations",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Mera naam", "right": "My name"},
             {"left": "Main hoon", "right": "I am"},
             {"left": "Aap kahan se hain?", "right": "Where are you from?"},
             {"left": "Namaste", "right": "Hello / Greetings"},
         ]},
    ])

    # Skill 2: Animals (Janwar)
    s2 = models.Skill(unit_id=unit1.id, title="Animals", icon_emoji="🐘", order_index=2, xp_per_lesson=10, total_lessons=3)
    db.add(s2)
    db.flush()
    _add_lesson(db, s2.id, 1, "Pets", 1, [
        {"type": "multiple_choice", "prompt": "What does 'कुत्ता (Kutta)' mean?",
         "correct_answer": "Dog", "options": ["Dog", "Cat", "Bird", "Fish"],
         "explanation": "'Kutta' means dog in Hindi."},
        {"type": "multiple_choice", "prompt": "How do you say 'Cat' in Hindi?",
         "correct_answer": "बिल्ली (Billi)",
         "options": ["कुत्ता (Kutta)", "बिल्ली (Billi)", "चिड़िया (Chidiya)", "मछली (Machhli)"]},
        {"type": "word_bank", "prompt": "Arrange: 'The dog is big' (Romanized)",
         "correct_answer": "Kutta bada hai",
         "word_bank": ["Kutta", "bada", "hai", "chota", "Billi", "kali"]},
        {"type": "fill_blank", "prompt": "_____ (Billi) means cat in Hindi.",
         "correct_answer": "Billi"},
        {"type": "type_answer", "prompt": "How do you say 'Fish' in Hindi (Romanized)?",
         "correct_answer": "Machhli"},
    ])
    _add_lesson(db, s2.id, 2, "Wild Animals", 1, [
        {"type": "multiple_choice", "prompt": "What is 'शेर (Sher)' in Hindi?",
         "correct_answer": "Lion", "options": ["Lion", "Tiger", "Bear", "Elephant"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Elephant' in Hindi?",
         "correct_answer": "हाथी (Haathi)",
         "options": ["शेर (Sher)", "हाथी (Haathi)", "बाघ (Baagh)", "भालू (Bhaalu)"]},
        {"type": "match_pairs", "prompt": "Match Hindi animals to English",
         "correct_answer": "matched",
         "pairs": [
             {"left": "कुत्ता", "right": "Dog"},
             {"left": "बिल्ली", "right": "Cat"},
             {"left": "हाथी", "right": "Elephant"},
             {"left": "शेर", "right": "Lion"},
         ]},
        {"type": "word_bank", "prompt": "Arrange: 'The elephant is big' (Romanized)",
         "correct_answer": "Haathi bada hai",
         "word_bank": ["Haathi", "bada", "hai", "chota", "Sher", "tez"]},
        {"type": "fill_blank", "prompt": "_____ (Baagh) means tiger in Hindi.",
         "correct_answer": "Baagh"},
    ])
    _add_lesson(db, s2.id, 3, "Describing Animals", 2, [
        {"type": "multiple_choice", "prompt": "What does 'बड़ा (Bada)' mean in Hindi?",
         "correct_answer": "Big", "options": ["Small", "Big", "Fast", "Slow"]},
        {"type": "word_bank", "prompt": "Arrange: 'The small cat is white' (Romanized)",
         "correct_answer": "Choti billi safed hai",
         "word_bank": ["Choti", "billi", "safed", "hai", "kali", "badi", "kutta"]},
        {"type": "fill_blank", "prompt": "Kutta _____ aur tez hai. (The dog is big and fast.)",
         "correct_answer": "bada"},
        {"type": "type_answer", "prompt": "How do you say 'The black cat' in Hindi (Romanized)?",
         "correct_answer": "Kaali billi"},
        {"type": "match_pairs", "prompt": "Match Hindi adjectives to meanings",
         "correct_answer": "matched",
         "pairs": [
             {"left": "बड़ा (Bada)", "right": "Big"},
             {"left": "छोटा (Chota)", "right": "Small"},
             {"left": "तेज़ (Tez)", "right": "Fast"},
             {"left": "सफ़ेद (Safed)", "right": "White"},
         ]},
    ])

    # Skill 3: Colors (Rang)
    s3 = models.Skill(unit_id=unit1.id, title="Colors", icon_emoji="🎨", order_index=3, xp_per_lesson=10, total_lessons=3)
    db.add(s3)
    db.flush()
    _add_lesson(db, s3.id, 1, "Basic Colors", 1, [
        {"type": "multiple_choice", "prompt": "What does 'लाल (Laal)' mean in Hindi?",
         "correct_answer": "Red", "options": ["Red", "Blue", "Green", "Yellow"],
         "explanation": "'Laal' means red in Hindi."},
        {"type": "multiple_choice", "prompt": "How do you say 'Blue' in Hindi?",
         "correct_answer": "नीला (Neela)",
         "options": ["लाल (Laal)", "नीला (Neela)", "हरा (Hara)", "पीला (Peela)"]},
        {"type": "match_pairs", "prompt": "Match Hindi colors to English",
         "correct_answer": "matched",
         "pairs": [
             {"left": "लाल", "right": "Red"},
             {"left": "नीला", "right": "Blue"},
             {"left": "हरा", "right": "Green"},
             {"left": "पीला", "right": "Yellow"},
         ]},
        {"type": "fill_blank", "prompt": "Aasman _____ hai. (The sky is blue.)",
         "correct_answer": "neela"},
        {"type": "word_bank", "prompt": "Arrange: 'The apple is red' (Romanized)",
         "correct_answer": "Seb laal hai",
         "word_bank": ["Seb", "laal", "hai", "neela", "bada", "hara"]},
    ])
    _add_lesson(db, s3.id, 2, "More Colors", 1, [
        {"type": "multiple_choice", "prompt": "What is 'सफ़ेद (Safed)' in Hindi?",
         "correct_answer": "White", "options": ["Black", "White", "Purple", "Orange"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Black' in Hindi?",
         "correct_answer": "काला (Kaala)",
         "options": ["सफ़ेद (Safed)", "काला (Kaala)", "नारंगी (Narangi)", "बैंगनी (Baingani)"]},
        {"type": "match_pairs", "prompt": "Match more Hindi colors",
         "correct_answer": "matched",
         "pairs": [
             {"left": "सफ़ेद", "right": "White"},
             {"left": "काला", "right": "Black"},
             {"left": "नारंगी", "right": "Orange"},
             {"left": "बैंगनी", "right": "Purple"},
         ]},
        {"type": "fill_blank", "prompt": "Raat _____ hai. (The night is black.)",
         "correct_answer": "kaali"},
        {"type": "type_answer", "prompt": "How do you say 'Orange' in Hindi (Romanized)?",
         "correct_answer": "Narangi"},
    ])
    _add_lesson(db, s3.id, 3, "Colors in Context", 2, [
        {"type": "word_bank", "prompt": "Arrange: 'The green bird is beautiful' (Romanized)",
         "correct_answer": "Hara pakshi sundar hai",
         "word_bank": ["Hara", "pakshi", "sundar", "hai", "badsurat", "laal", "bada"]},
        {"type": "multiple_choice", "prompt": "Pakshi _____ hai. (The bird is yellow.)",
         "correct_answer": "peela", "options": ["laal", "neela", "peela", "hara"]},
        {"type": "fill_blank", "prompt": "Ghaas _____ hai. (The grass is green.)",
         "correct_answer": "hari"},
        {"type": "type_answer", "prompt": "What color is 'baingani' in Hindi?",
         "correct_answer": "Purple"},
        {"type": "match_pairs", "prompt": "Complete Hindi color review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Laal", "right": "Red"},
             {"left": "Neela", "right": "Blue"},
             {"left": "Narangi", "right": "Orange"},
             {"left": "Baingani", "right": "Purple"},
         ]},
    ])

    # Checkpoint 1
    cp1 = models.Skill(unit_id=unit1.id, title="Checkpoint", icon_emoji="⭐", order_index=4, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp1)
    db.flush()
    _add_lesson(db, cp1.id, 1, "Hindi Unit 1 Checkpoint", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'Hello' in Hindi?",
         "correct_answer": "Namaste", "options": ["Namaste", "Dhanyavaad", "Haan", "Narangi"]},
        {"type": "multiple_choice", "prompt": "What color is 'Laal'?",
         "correct_answer": "Red", "options": ["Blue", "Green", "Red", "Yellow"]},
        {"type": "word_bank", "prompt": "Arrange: 'The black dog is big' (Romanized)",
         "correct_answer": "Kaala kutta bada hai",
         "word_bank": ["Kaala", "kutta", "bada", "hai", "chota", "billi"]},
        {"type": "fill_blank", "prompt": "Aasman _____ hai. (The sky is blue.)",
         "correct_answer": "neela"},
        {"type": "match_pairs", "prompt": "Unit 1 Hindi Review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Namaste", "right": "Hello"},
             {"left": "Laal", "right": "Red"},
             {"left": "Kutta", "right": "Dog"},
             {"left": "Dhanyavaad", "right": "Thank you"},
         ]},
    ])

    # ─── UNIT 2: PARIVAR (Family) ───
    unit2 = models.Unit(
        course_id=course_id,
        title="Unit 2: Parivar (Family)",
        description="Talk about your family in Hindi.",
        order_index=2,
        color="#FF9600",
        guidebook_text="""## Unit 2 Guide — Family (Parivar)

**Key Vocabulary:**
- माँ (Maa) → Mother
- पिता (Pita) → Father
- भाई (Bhai) → Brother
- बहन (Bahan) → Sister
- दादा (Dada) → Grandfather (paternal)
- दादी (Dadi) → Grandmother (paternal)

**Grammar Tip:** Use 'मेरा/मेरी (Mera/Meri)' for 'my' — 'mera' for masculine nouns and 'meri' for feminine.
- Mera bhai → My brother
- Meri bahan → My sister

**Numbers 1–5:** Ek, Do, Teen, Chaar, Paanch
""",
    )
    db.add(unit2)
    db.flush()

    # Skill 4: Family Members
    s4 = models.Skill(unit_id=unit2.id, title="Family", icon_emoji="👨‍👩‍👧", order_index=1, xp_per_lesson=12, total_lessons=3)
    db.add(s4)
    db.flush()
    _add_lesson(db, s4.id, 1, "Parents & Siblings", 1, [
        {"type": "multiple_choice", "prompt": "What does 'माँ (Maa)' mean?",
         "correct_answer": "Mother", "options": ["Father", "Mother", "Sister", "Brother"],
         "explanation": "'Maa' means mother. 'Pita' means father."},
        {"type": "multiple_choice", "prompt": "How do you say 'Brother' in Hindi?",
         "correct_answer": "भाई (Bhai)",
         "options": ["बहन (Bahan)", "भाई (Bhai)", "पिता (Pita)", "माँ (Maa)"],
         "explanation": "'Bhai' = brother, 'Bahan' = sister."},
        {"type": "match_pairs", "prompt": "Match Hindi family members",
         "correct_answer": "matched",
         "pairs": [
             {"left": "माँ", "right": "Mother"},
             {"left": "पिता", "right": "Father"},
             {"left": "भाई", "right": "Brother"},
             {"left": "बहन", "right": "Sister"},
         ]},
        {"type": "fill_blank", "prompt": "Meri _____ ka naam Priya hai. (My sister's name is Priya.)",
         "correct_answer": "bahan"},
        {"type": "word_bank", "prompt": "Arrange: 'My brother is tall' (Romanized)",
         "correct_answer": "Mera bhai lamba hai",
         "word_bank": ["Mera", "bhai", "lamba", "hai", "chota", "bahan", "bada"]},
    ])
    _add_lesson(db, s4.id, 2, "Grandparents & Extended", 1, [
        {"type": "multiple_choice", "prompt": "What is 'दादा (Dada)' in Hindi?",
         "correct_answer": "Grandfather", "options": ["Grandmother", "Grandfather", "Uncle", "Cousin"],
         "explanation": "'Dada' = grandfather (paternal), 'Dadi' = grandmother (paternal)."},
        {"type": "match_pairs", "prompt": "Match extended family in Hindi",
         "correct_answer": "matched",
         "pairs": [
             {"left": "दादा", "right": "Grandfather"},
             {"left": "दादी", "right": "Grandmother"},
             {"left": "चाचा", "right": "Uncle"},
             {"left": "चचेरा भाई", "right": "Cousin"},
         ]},
        {"type": "fill_blank", "prompt": "Mera _____ aassi saal ka hai. (My grandfather is eighty.)",
         "correct_answer": "dada"},
        {"type": "word_bank", "prompt": "Arrange: 'My grandmother is kind' (Romanized)",
         "correct_answer": "Meri dadi dayaalu hai",
         "word_bank": ["Meri", "dadi", "dayaalu", "hai", "acchi", "dada", "badi"]},
        {"type": "type_answer", "prompt": "How do you say 'Uncle' in Hindi (Romanized)?",
         "correct_answer": "Chacha"},
    ])
    _add_lesson(db, s4.id, 3, "Describing Family", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'My family is big' in Hindi?",
         "correct_answer": "Mera parivar bada hai",
         "options": ["Mera parivar bada hai", "Mera parivar chota hai", "Mera bhai bada hai", "Mere parents tall hain"]},
        {"type": "word_bank", "prompt": "Arrange: 'I have two brothers' (Romanized)",
         "correct_answer": "Mere do bhai hain",
         "word_bank": ["Mere", "do", "bhai", "hain", "teen", "bahan", "ek"]},
        {"type": "fill_blank", "prompt": "Meri ek _____ hai. (I have one sister.)",
         "correct_answer": "bahan"},
        {"type": "type_answer", "prompt": "How do you say 'My parents are kind' in Hindi?",
         "correct_answer": "Mere parents dayaalu hain"},
        {"type": "match_pairs", "prompt": "Match Hindi possessives",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Meri maa", "right": "My mother"},
             {"left": "Tera pita", "right": "Your father"},
             {"left": "Mere bhai", "right": "My brothers"},
             {"left": "Uski dadi", "right": "His/her grandmother"},
         ]},
    ])

    # Skill 5: Numbers (Ginti)
    s5 = models.Skill(unit_id=unit2.id, title="Numbers", icon_emoji="🔢", order_index=2, xp_per_lesson=12, total_lessons=3)
    db.add(s5)
    db.flush()
    _add_lesson(db, s5.id, 1, "Numbers 1-5", 1, [
        {"type": "multiple_choice", "prompt": "What is 'तीन (Teen)' in Hindi?",
         "correct_answer": "3", "options": ["1", "2", "3", "4"],
         "explanation": "Ek=1, Do=2, Teen=3, Chaar=4, Paanch=5"},
        {"type": "match_pairs", "prompt": "Match Hindi numbers",
         "correct_answer": "matched",
         "pairs": [
             {"left": "एक (Ek)", "right": "1"},
             {"left": "दो (Do)", "right": "2"},
             {"left": "तीन (Teen)", "right": "3"},
             {"left": "चार (Chaar)", "right": "4"},
         ]},
        {"type": "fill_blank", "prompt": "Ek, do, teen, chaar, _____ (five in Hindi)",
         "correct_answer": "paanch"},
        {"type": "word_bank", "prompt": "Arrange: 'I have three cats' (Romanized)",
         "correct_answer": "Mere paas teen billi hain",
         "word_bank": ["Mere", "paas", "teen", "billi", "hain", "do", "kutta"]},
        {"type": "type_answer", "prompt": "How do you say 'Two dogs' in Hindi (Romanized)?",
         "correct_answer": "Do kutte"},
    ])
    _add_lesson(db, s5.id, 2, "Numbers 6-10", 1, [
        {"type": "multiple_choice", "prompt": "What is 'सात (Saat)' in Hindi?",
         "correct_answer": "7", "options": ["6", "7", "8", "9"]},
        {"type": "match_pairs", "prompt": "Match higher Hindi numbers",
         "correct_answer": "matched",
         "pairs": [
             {"left": "छः (Chhah)", "right": "6"},
             {"left": "सात (Saat)", "right": "7"},
             {"left": "आठ (Aath)", "right": "8"},
             {"left": "दस (Das)", "right": "10"},
         ]},
        {"type": "fill_blank", "prompt": "Chhah, saat, aath, nau, _____ (10 in Hindi)",
         "correct_answer": "das"},
        {"type": "word_bank", "prompt": "Arrange: 'I have eight dogs' (Romanized)",
         "correct_answer": "Mere paas aath kutte hain",
         "word_bank": ["Mere", "paas", "aath", "kutte", "hain", "saat", "billi"]},
        {"type": "type_answer", "prompt": "How do you say '10' in Hindi (Romanized)?",
         "correct_answer": "Das"},
    ])
    _add_lesson(db, s5.id, 3, "Counting Practice", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'How many?' in Hindi?",
         "correct_answer": "Kitne?", "options": ["Kitne?", "Kya?", "Kahan?", "Kab?"]},
        {"type": "word_bank", "prompt": "Arrange: 'I have five sisters' (Romanized)",
         "correct_answer": "Meri paanch bahanen hain",
         "word_bank": ["Meri", "paanch", "bahanen", "hain", "teen", "bhai", "saat"]},
        {"type": "fill_blank", "prompt": "Mere paas _____ bhai hain. (I have seven brothers.)",
         "correct_answer": "saat"},
        {"type": "type_answer", "prompt": "What is '9' in Hindi (Romanized)?",
         "correct_answer": "Nau"},
        {"type": "match_pairs", "prompt": "Final number review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Paanch", "right": "5"},
             {"left": "Saat", "right": "7"},
             {"left": "Nau", "right": "9"},
             {"left": "Das", "right": "10"},
         ]},
    ])

    # Checkpoint 2
    cp2 = models.Skill(unit_id=unit2.id, title="Checkpoint", icon_emoji="⭐", order_index=3, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp2)
    db.flush()
    _add_lesson(db, cp2.id, 1, "Hindi Unit 2 Checkpoint", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'Mother' in Hindi?",
         "correct_answer": "Maa", "options": ["Pita", "Maa", "Bhai", "Dada"]},
        {"type": "multiple_choice", "prompt": "What is 'Paanch' in Hindi?",
         "correct_answer": "5", "options": ["3", "4", "5", "6"]},
        {"type": "word_bank", "prompt": "Arrange: 'My grandmother has two cats' (Romanized)",
         "correct_answer": "Meri dadi ke paas do billi hain",
         "word_bank": ["Meri", "dadi", "ke", "paas", "do", "billi", "hain", "teen"]},
        {"type": "fill_blank", "prompt": "Mera _____ aassi saal ka hai. (grandfather)",
         "correct_answer": "dada"},
        {"type": "type_answer", "prompt": "How do you say '7' in Hindi (Romanized)?",
         "correct_answer": "Saat"},
    ])

    # ─── UNIT 3: KHAANA AUR PEEYA (Food & Drink) ───
    unit3 = models.Unit(
        course_id=course_id,
        title="Unit 3: Khaana & Peeya (Food & Drink)",
        description="Order food and drinks at an Indian restaurant.",
        order_index=3,
        color="#1CB0F6",
        guidebook_text="""## Unit 3 Guide — Food & Drink

**Key Vocabulary:**
- सेब (Seb) → Apple
- रोटी (Roti) → Bread/Flatbread
- पानी (Paani) → Water
- दूध (Doodh) → Milk
- चावल (Chaaval) → Rice
- चाय (Chai) → Tea

**Useful Phrases:**
- Mujhe... chahiye → I want...
- Kitna hai? → How much is it?
- Bill laaiye → Bring the bill
- Mujhe bhookh lagi hai → I am hungry
""",
    )
    db.add(unit3)
    db.flush()

    # Skill 6: Food
    s6 = models.Skill(unit_id=unit3.id, title="Food", icon_emoji="🍛", order_index=1, xp_per_lesson=14, total_lessons=3)
    db.add(s6)
    db.flush()
    _add_lesson(db, s6.id, 1, "Fruits & Staples", 1, [
        {"type": "multiple_choice", "prompt": "What is 'सेब (Seb)' in Hindi?",
         "correct_answer": "Apple", "options": ["Apple", "Bread", "Water", "Milk"]},
        {"type": "multiple_choice", "prompt": "How do you say 'Rice' in Hindi?",
         "correct_answer": "चावल (Chaaval)",
         "options": ["रोटी (Roti)", "चावल (Chaaval)", "दूध (Doodh)", "पानी (Paani)"]},
        {"type": "match_pairs", "prompt": "Match Hindi food words",
         "correct_answer": "matched",
         "pairs": [
             {"left": "सेब", "right": "Apple"},
             {"left": "रोटी", "right": "Bread"},
             {"left": "चावल", "right": "Rice"},
             {"left": "पानी", "right": "Water"},
         ]},
        {"type": "fill_blank", "prompt": "Mujhe _____ chahiye. (I want water.)",
         "correct_answer": "paani"},
        {"type": "word_bank", "prompt": "Arrange: 'The apple is red and sweet' (Romanized)",
         "correct_answer": "Seb laal aur meetha hai",
         "word_bank": ["Seb", "laal", "aur", "meetha", "hai", "khatta", "bada"]},
    ])
    _add_lesson(db, s6.id, 2, "Drinks & Staples", 1, [
        {"type": "multiple_choice", "prompt": "What is 'चाय (Chai)'?",
         "correct_answer": "Tea", "options": ["Water", "Milk", "Tea", "Juice"]},
        {"type": "match_pairs", "prompt": "Match Hindi drinks",
         "correct_answer": "matched",
         "pairs": [
             {"left": "पानी", "right": "Water"},
             {"left": "दूध", "right": "Milk"},
             {"left": "रस", "right": "Juice"},
             {"left": "चाय", "right": "Tea"},
         ]},
        {"type": "fill_blank", "prompt": "Mujhe _____ pasand hai. (I like tea.)",
         "correct_answer": "chai"},
        {"type": "word_bank", "prompt": "Arrange: 'I drink water every day' (Romanized)",
         "correct_answer": "Main roz paani peeta hoon",
         "word_bank": ["Main", "roz", "paani", "peeta", "hoon", "doodh", "hamesha"]},
        {"type": "type_answer", "prompt": "How do you say 'Juice' in Hindi (Romanized)?",
         "correct_answer": "Ras"},
    ])
    _add_lesson(db, s6.id, 3, "Ordering Food", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'I want rice'?",
         "correct_answer": "Mujhe chaaval chahiye",
         "options": ["Mujhe chaaval chahiye", "Mujhe chaaval pasand hai", "Mere paas chaaval hai", "Main chaaval hoon"]},
        {"type": "word_bank", "prompt": "Arrange: 'I would like bread and water' (Romanized)",
         "correct_answer": "Mujhe roti aur paani chahiye",
         "word_bank": ["Mujhe", "roti", "aur", "paani", "chahiye", "doodh", "chaaval"]},
        {"type": "fill_blank", "prompt": "Aap kya _____ chahenge? (What would you like to have?)",
         "correct_answer": "khaana"},
        {"type": "type_answer", "prompt": "How do you say 'The bill, please' in Hindi?",
         "correct_answer": "Bill laaiye"},
        {"type": "match_pairs", "prompt": "Match Hindi food phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Mujhe... chahiye", "right": "I want..."},
             {"left": "Mujhe pasand hai", "right": "I like..."},
             {"left": "Mujhe pasand nahin", "right": "I don't like..."},
             {"left": "Bill", "right": "The bill"},
         ]},
    ])

    # Skill 7: Restaurant
    s7 = models.Skill(unit_id=unit3.id, title="Restaurant", icon_emoji="🍽️", order_index=2, xp_per_lesson=14, total_lessons=3)
    db.add(s7)
    db.flush()
    _add_lesson(db, s7.id, 1, "At the Restaurant", 1, [
        {"type": "multiple_choice", "prompt": "How do you ask 'What would you recommend?' in Hindi?",
         "correct_answer": "Aap kya suggest karenge?",
         "options": ["Aap kya suggest karenge?", "Kitna hai?", "Bill laaiye", "Kahan hai?"]},
        {"type": "match_pairs", "prompt": "Match Hindi restaurant phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Do logon ki mez", "right": "A table for two"},
             {"left": "Menu", "right": "The menu"},
             {"left": "Waiter", "right": "The waiter"},
             {"left": "Tip", "right": "The tip"},
         ]},
        {"type": "fill_blank", "prompt": "Kya aapke paas _____ khaana hai? (Do you have vegetarian food?)",
         "correct_answer": "shaakahaari"},
        {"type": "word_bank", "prompt": "Arrange: 'A table for two, please' (Romanized)",
         "correct_answer": "Do logon ki mez kripaya",
         "word_bank": ["Do", "logon", "ki", "mez", "kripaya", "teen", "chaar"]},
        {"type": "type_answer", "prompt": "How do you say 'The menu' in Hindi?",
         "correct_answer": "Menu"},
    ])
    _add_lesson(db, s7.id, 2, "Ordering & Paying", 1, [
        {"type": "multiple_choice", "prompt": "How do you say 'How much does it cost?' in Hindi?",
         "correct_answer": "Kitna hai?",
         "options": ["Kaise ho?", "Kitna hai?", "Kahan hai?", "Kya chahiye?"]},
        {"type": "word_bank", "prompt": "Arrange: 'The rice costs ten rupees' (Romanized)",
         "correct_answer": "Chaaval das rupaye ka hai",
         "word_bank": ["Chaaval", "das", "rupaye", "ka", "hai", "roti", "paanch"]},
        {"type": "fill_blank", "prompt": "Kya aap _____ la sakte hain? (Can you bring the bill?)",
         "correct_answer": "bill"},
        {"type": "type_answer", "prompt": "How do you say 'Is service included?' in Hindi?",
         "correct_answer": "Kya service charge shamil hai?"},
        {"type": "match_pairs", "prompt": "Match Hindi payment phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Kitna hai?", "right": "How much is it?"},
             {"left": "Bill", "right": "The bill"},
             {"left": "Tip", "right": "The tip"},
             {"left": "Nakad mein", "right": "In cash"},
         ]},
    ])
    _add_lesson(db, s7.id, 3, "Food Preferences", 2, [
        {"type": "multiple_choice", "prompt": "How do you say 'I am vegetarian' in Hindi?",
         "correct_answer": "Main shaakahaari hoon",
         "options": ["Main shaakahaari hoon", "Main maas khaata hoon", "Mujhe chai pasand hai", "Mujhe bhookh lagi hai"]},
        {"type": "word_bank", "prompt": "Arrange: 'I am allergic to milk' (Romanized)",
         "correct_answer": "Mujhe doodh se allergy hai",
         "word_bank": ["Mujhe", "doodh", "se", "allergy", "hai", "paani", "roti"]},
        {"type": "fill_blank", "prompt": "Mujhe _____ lagi hai. (I am hungry.)",
         "correct_answer": "bhookh"},
        {"type": "type_answer", "prompt": "How do you say 'The food is delicious' in Hindi?",
         "correct_answer": "Khaana bahut swaadisht hai"},
        {"type": "match_pairs", "prompt": "Match Hindi food preference phrases",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Mujhe bhookh lagi hai", "right": "I am hungry"},
             {"left": "Mujhe pyaas lagi hai", "right": "I am thirsty"},
             {"left": "Bahut swaadisht", "right": "Very delicious"},
             {"left": "Mujhe pasand nahin", "right": "I don't like it"},
         ]},
    ])

    # Checkpoint 3
    cp3 = models.Skill(unit_id=unit3.id, title="Checkpoint", icon_emoji="⭐", order_index=3, xp_per_lesson=15, total_lessons=1, is_checkpoint=True)
    db.add(cp3)
    db.flush()
    _add_lesson(db, cp3.id, 1, "Hindi Unit 3 Checkpoint", 2, [
        {"type": "multiple_choice", "prompt": "What is 'Chaaval' in Hindi?",
         "correct_answer": "Rice", "options": ["Bread", "Rice", "Chicken", "Apple"]},
        {"type": "multiple_choice", "prompt": "How do you say 'The bill, please' in Hindi?",
         "correct_answer": "Bill laaiye",
         "options": ["Mujhe paani chahiye", "Bill laaiye", "Kitna hai?", "Mujhe pasand hai"]},
        {"type": "word_bank", "prompt": "Arrange: 'I want bread and water' (Romanized)",
         "correct_answer": "Mujhe roti aur paani chahiye",
         "word_bank": ["Mujhe", "roti", "aur", "paani", "chahiye", "doodh", "chaaval"]},
        {"type": "fill_blank", "prompt": "Mujhe _____ lagi hai. (I am hungry.)",
         "correct_answer": "bhookh"},
        {"type": "match_pairs", "prompt": "Hindi Unit 3 Final Review",
         "correct_answer": "matched",
         "pairs": [
             {"left": "Roti", "right": "Bread"},
             {"left": "Paani", "right": "Water"},
             {"left": "Bill", "right": "The bill"},
             {"left": "Mujhe chahiye", "right": "I want"},
         ]},
    ])


if __name__ == "__main__":
    seed()

