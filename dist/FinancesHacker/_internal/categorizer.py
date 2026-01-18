import pandas as pd

# --- DICCIONARI DE REGLES ---
REGLES = {
    "🛒 Supermercat i Pa": [
        "mercadona", "lidl", "dia", "consum", "carrefour", "bonpreu", "ametller", "caprabo", 
        "condis", "supermercado", "supermercat", "aldi", "bon area", "valvi", "coaliment", 
        "proxim", "badulaque", "colmado", "cash carry", "fresh fruit", "welbees", "shamim", 
        "reehan", "naveed", "maliks", "alimentacio", "turris", "macxipa", "vivari", 
        "forn", "pastisseria", "dolc", "turroneria", "fruita", "veritas", "sorli", 
        "alcampo", "coviran", "super", "market", "bode"
    ],
    
    "🍽️ Restaurants i Fast Food": [
        "restaurant", "bar", "mcdonald", "burger", "glovo", "uber eats", "just eat", 
        "frankfurt", "cafeteria", "heymei", "burros cantina", "singlot", "bocca", "luigi", 
        "els pollos", "la taska", "amorino", "che pibe", "groin", "grasialta", "kuta", 
        "goiko", "healthypoke", "leccabaffi", "maltese falcon", "tutti frutti", "cucurulla", 
        "al taglio", "flores paris", "kebab", "el celler", "forno deroma", "la citta", 
        "venchi", "vinaio", "pizza", "oishi", "sushi", "crepe", "dulce salat", "macchina", 
        "del molino", "dublins", "el 5", "telecogresca", "cafe", "bistrot", "poke", 
        "tapas", "tasca", "wok", "ramen", "xurreria", "buenas migas", "vicio", "gelat",
        "el sabor", "take away", "calima", "kuyi", "1012 viena", "relish", "brooklyn"
    ],
    
    "🎭 Discoteca i Festa": [
        "discoteca", "club", "nocturn", "costa breve", "premiumguest", "fourvenues", 
        "le cyrano", "discocil", "billar", "bling bling", "la biblio", "sutton", "apolo", 
        "razzmatazz", "twenties", "mirablau", "clubtickets", "sala", "opium", "pacha",
        "amnesia", "duplex", "enjoy", "xceed", "boda", "party"
    ],
    
    "🛍️ Shopping i Roba": [
        "zara", "nike", "el corte ingles", "adolfo dominguez", "logo outlet", "fashion look", 
        "decathlon", "uniqlo", "pull", "bear", "stradivarius", "mango", 
        "bazar", "perfumeries", "tavana", "elixir", "cortefiel", "macson", "tezenis", 
        "bershka", "farfetch", "alpargatus", "sportiberica", "mycorner"
    ],

    "🚗 Transport i Viatges": [
        "repsol", "cepsa", "bp", "galp", "esclatoil", "uber", "bolt", "cabify", "renfe", 
        "tmb", "metro", "peatge", "parking", "bsm", "t mobilitat", "fgc", "estacionament", 
        "sants estac", "taxi", "balearia", "ryanair", "vueling", "cooltra", "sarfa", 
        "airalo", "ballenoil", "opcions vials"
    ],
    
    "🎾 Esport i Gimnàs": [
        "gimnas", "gym", "dir", "club", "padel", "tennis", "cem", "sports everest", 
        "bowling", "vall hebron", "tres veintisis"
    ],

    "🎬 Oci i Subscripcions": [
        "cinema", "netflix", "spotify", "hbo", "prime video", "aribau", "bosque", "mooby", 
        "grandvalira", "portaventura", "electronic ar", "hispano fran", "club volei", "entrada",
        "apple.com", "carnet jove", "teatre", "dice.fm", "immfly", "ticket"
    ],

    "💊 Salut i Farmàcia": [
        "farmacia", "centre medic", "metge", "hospital", "dental", "unidocencia"
    ],

    "💇 Perruqueria i Estètica": [
        "barber", "perruqueria", "hair", "peluqueria", "the corner", "mapa 3", "pere iv"
    ],

    "🏠 Casa i Serveis": [
        "endesa", "naturgy", "iberdrola", "aigua", "lloguer", "hipoteca", "comunitat", 
        "internet", "movistar", "vodafone", "orange", "digi", "tintoreria", "recibos", "tributs"
    ],
    
    "💸 Transferències / Bizum": [
        "bizum", "transferencia", "trf", "revolut", "paypal", "verse", "sumup"
    ],
    
    "🏦 Banc i Caixer": [
        "comissio", "manteniment", "interessos", "liquidacio", "reint", "caixer", "banc"
    ],
    
    "💼 Nòmina / Ingressos": [
        "nomina", "ingres", "transferencia a favor", "abonament"
    ]
}

def categoritzar_moviment(concepte, import_moviment):
    text = str(concepte).lower()
    
    for categoria, paraules_clau in REGLES.items():
        for paraula in paraules_clau:
            if paraula in text:
                return categoria
    
    if import_moviment > 0:
        return "💰 Altres Ingressos"
    else:
        return "❓ Altres Despeses"

def aplicar_categories(df):
    if df.empty:
        return df
    
    df['categoria'] = df.apply(
        lambda row: categoritzar_moviment(row['concepte'], row['import']), axis=1
    )
    return df