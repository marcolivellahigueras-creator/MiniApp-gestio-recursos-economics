import pandas as pd

def netejar_numero(valor):
    """
    Transforma '-20,00EUR' -> -20.0
    Transforma '1.200,50' -> 1200.5
    """
    if isinstance(valor, (int, float)):
        return valor
    
    if isinstance(valor, str):
        # 1. Netegem brossa (EUR, espais, símbols)
        text_net = valor.replace('€', '').replace('EUR', '').replace('eur', '').strip()
        
        # 2. Cas especial: Si és buit després de netejar
        if not text_net:
            return 0.0
            
        # 3. Gestió Format Espanyol (1.000,00) vs Anglès (1,000.00)
        # Si hi ha coma al final (ex: ,00 o ,50), assumim format espanyol
        if ',' in text_net and '.' in text_net:
            # Cas: 1.200,50 -> Treiem el punt de miler, canviem coma per punt
            text_net = text_net.replace('.', '').replace(',', '.')
        elif ',' in text_net:
            # Cas: 20,00 -> Canviem coma per punt
            text_net = text_net.replace(',', '.')
            
        try:
            return float(text_net)
        except:
            return 0.0
    return 0.0

def normalitzar_dades(df_raw, banc):
    df = df_raw.copy()
    
    # --- CONFIGURACIÓ IMAGIN / CAIXABANK ---
    if banc == "Imagin / CaixaBank":
        # 1. Busquem on comença la taula real
        header_row = None
        for i, row in df.iterrows():
            row_str = row.astype(str).str.lower().tolist()
            # Busquem fila que tingui 'fecha' i 'importe' (o amount)
            if any("fecha" in s for s in row_str) and any("importe" in s for s in row_str):
                header_row = i
                break
        
        if header_row is not None:
            df.columns = df.iloc[header_row]
            df = df[header_row + 1:].copy()
        
        # 2. ELIMINEM EXPLICITAMENT LA COLUMNA SALDO
        # Així evitem que la sumi per error si es confon
        cols_a_esborrar = [c for c in df.columns if 'saldo' in str(c).lower()]
        if cols_a_esborrar:
            df = df.drop(columns=cols_a_esborrar)

        # 3. Mapegem només el que volem
        mapa = {
            'Data': 'data', 'Fecha': 'data', 'Fecha operación': 'data', 'F. valor': 'data',
            'Concepte': 'concepte', 'Concepto': 'concepte',
            'Import': 'import', 'Importe': 'import', 'Importe EUR': 'import'
        }
        df = df.rename(columns=mapa)

    # --- CONFIGURACIÓ PROVA ---
    elif banc == "Prova / Estàndard":
        df = df.rename(columns={'Data': 'data', 'Concepte': 'concepte', 'Import': 'import'})

    # --- VALIDACIÓ FINAL ---
    required_cols = ['data', 'concepte', 'import']
    available_cols = [c for c in required_cols if c in df.columns]
    
    if 'import' not in available_cols:
        # Si no troba la columna import, parem màquines
        raise ValueError("No he trobat la columna 'Import' o 'Importe'. Revisa l'Excel.")

    df = df[available_cols].copy()
    
    # Convertim tipus
    df['data'] = pd.to_datetime(df['data'], dayfirst=True, errors='coerce')
    df['import'] = df['import'].apply(netejar_numero)
    df = df.dropna(subset=['data'])
    
    return df.sort_values('data', ascending=False)