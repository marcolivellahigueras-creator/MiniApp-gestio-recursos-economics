# 💸 Finances Hacker

Una aplicació de visualització i anàlisi de finances personals feta amb **Streamlit**. Permet carregar extractes bancaris (Excel o CSV) i obtenir una visió clara dels teus ingressos, despeses i estalvis amb gràfics interactius.

## 🚀 Característiques

- **📂 Importació fàcil**: Suporta fitxers Excel (.xlsx) i CSV d'Imagin/CaixaBank
- **🏷️ Categorització automàtica**: Classifica moviments automàticament (supermercats, restaurants, transport, oci, etc.)
- **📊 Dashboard interactiu**: Gràfics visuals amb Plotly
- **🔍 Filtres dinàmics**: Filtra per dates i categories
- **📈 Evolució temporal**: Visualitza com evolucionen les teves despeses al llarg del temps
- **🔎 Detall de moviments**: Revisa cada transacció individual

## 📦 Requisits

- Python 3.8+
- Streamlit
- Pandas
- Plotly

## 🛠️ Instal·lació

1. Clona o descarrega el projecte
2. Instal·la les dependències:

```bash
pip install streamlit pandas plotly openpyxl
```

## ▶️ Ús

### Opció 1: Executable (Recomanat) 🖱️
Simplement fes doble clic a **`FinancesHacker.exe`** i l'aplicació s'obrirà automàticament al navegador. No cal tenir Python instal·lat!

### Opció 2: Executar amb Python
```bash
streamlit run app.py
```

### Opció 3: Usar el launcher (amb navegador automàtic)
```bash
python run.py
```

L'aplicació s'obrirà automàticament al navegador a `http://localhost:8501`

## 📁 Estructura del Projecte

```
Projecte1/
├── app.py           # Aplicació principal Streamlit (interfície)
├── categorizer.py   # Lògica de categorització de moviments
├── parsers.py       # Parsejadors per normalitzar dades bancàries
├── run.py           # Launcher amb obertura automàtica del navegador
└── README.md        # Aquest fitxer
```

## 🏦 Bancs Suportats

| Banc | Format |
|------|--------|
| Imagin / CaixaBank | Excel exportat des de l'app |
| Prova / Estàndard | CSV amb columnes: Data, Concepte, Import |

## 🏷️ Categories Automàtiques

L'aplicació categoritza els moviments automàticament:

- 🛒 **Supermercat i Pa**: Mercadona, Lidl, Carrefour...
- 🍽️ **Restaurants i Fast Food**: Glovo, Uber Eats, bars...
- 🎭 **Discoteca i Festa**: Clubs, sales de festa...
- 🛍️ **Shopping i Roba**: Zara, Nike, Decathlon...
- 🚗 **Transport i Viatges**: Uber, Renfe, TMB, gasolineres...
- 🎾 **Esport i Gimnàs**: Gimnasos, pàdel, tennis...
- 🎬 **Oci i Subscripcions**: Netflix, Spotify, cinemes...
- 💊 **Salut i Farmàcia**: Farmàcies, centres mèdics...
- 💇 **Perruqueria i Estètica**: Barbers, perruqueries...
- 🏠 **Casa i Serveis**: Llum, aigua, internet...
- 💸 **Transferències / Bizum**: Bizum, Revolut, PayPal...
- 🏦 **Banc i Caixer**: Comissions, interessos...
- 💼 **Nòmina / Ingressos**: Nòmines i ingressos

## 📸 Captures

L'aplicació mostra:
- **KPIs principals**: Ingressos, Despeses i Estalvi real
- **Gràfic de categories**: Distribució de despeses per categoria
- **Evolució temporal**: Tendències mensuals
- **Taula detallada**: Tots els moviments amb cercador

## 🔧 Personalització

Pots afegir noves paraules clau al diccionari `REGLES` dins de [categorizer.py](categorizer.py) per millorar la categorització segons els teus comerços habituals.

## 📝 Llicència

Projecte personal - Lliure per ús personal.

---

Fet amb ❤️ i Python
