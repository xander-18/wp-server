import pandas as pd
from datetime import datetime

def filter_valle_only(input_file='contact.csv', output_file=None):
    """
    Filtra contactos SOLO si contienen la palabra 'Valle' en el nombre
    y elimina duplicados por nombre y número.
    """

    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f'contactos_valle_{timestamp}.csv'

    try:
        print(f"📁 Leyendo archivo: {input_file}")
        df = pd.read_csv(input_file, encoding='utf-8')

        print(f"📊 Total de contactos originales: {len(df)}")
        print(f"📋 Columnas disponibles: {list(df.columns)}")

        palabra_clave = 'Valle'
        mask_valle = df['Nombre'].str.contains(palabra_clave, na=False, case=False)
        df_con_valle = df[mask_valle].copy()

        print(f"📌 Contactos con 'Valle': {len(df_con_valle)}")

        print("📱 Filtrando solo números válidos...")
        mask_no_lid = ~df_con_valle['ID WhatsApp'].str.contains('@lid', na=False)
        mask_numero_valido = df_con_valle['Número'].astype(str).str.match(r'^\d{8,15}$')
        mask_telefono_real = mask_no_lid & mask_numero_valido

        df_filtrado = df_con_valle[mask_telefono_real].copy()

        print(f"❌ Excluidos por @lid: {(~mask_no_lid).sum()}")
        print(f"❌ Excluidos por número inválido: {(~mask_numero_valido).sum()}")
        print(f"✅ Contactos válidos: {len(df_filtrado)}")

        if df_filtrado.empty:
            print("⚠️  No se encontraron contactos con 'Valle' que tengan números válidos")
            return

        print(f"\n--- Contactos filtrados ---")
        for idx, row in df_filtrado.iterrows():
            print(f"📌 {row['Nombre']} ({row['Número']})")

        df_sin_dup_numero = df_filtrado.drop_duplicates(subset=['Número'], keep='first')
        df_sin_duplicados = df_sin_dup_numero.drop_duplicates(subset=['Nombre'], keep='first')

        print(f"\n❌ Duplicados eliminados: {len(df_filtrado) - len(df_sin_duplicados)}")
        print(f"✅ Contactos únicos: {len(df_sin_duplicados)}")

        df_sin_duplicados.to_csv(output_file, index=False, encoding='utf-8')
        print(f"\n💾 Archivo guardado: {output_file}")

        return df_sin_duplicados

    except FileNotFoundError:
        print(f"❌ Archivo no encontrado: '{input_file}'")
    except Exception as e:
        print(f"❌ Error procesando el archivo: {e}")


def explorar_valle(input_file='contact.csv'):
    """
    Muestra cuántos contactos tienen la palabra 'Valle' y si tienen número o ID
    """
    try:
        df = pd.read_csv(input_file, encoding='utf-8')
        print(f"🔍 Explorando {len(df)} contactos...")

        mask_valle = df['Nombre'].str.contains('Valle', na=False, case=False)
        valle_count = mask_valle.sum()

        print(f"📌 Contactos con la palabra 'Valle': {valle_count}")

        if valle_count == 0:
            print("❌ No se encontraron contactos con 'Valle'")
            return

        df_valle = df[mask_valle]
        mask_lid = df_valle['ID WhatsApp'].str.contains('@lid', na=False)
        mask_numero_valido = df_valle['Número'].astype(str).str.match(r'^\d{8,15}$')

        contactos_con_lid = mask_lid.sum()
        contactos_con_numero = (~mask_lid & mask_numero_valido).sum()

        print(f"📱 Con número válido: {contactos_con_numero}")
        print(f"🆔 Con ID largo (@lid): {contactos_con_lid}")

        ejemplos = df_valle['Nombre'].head(5)
        print("\n📝 Ejemplos:")
        for i, nombre in enumerate(ejemplos, 1):
            print(f"   {i}. {nombre}")

    except Exception as e:
        print(f"❌ Error explorando el archivo: {e}")


if __name__ == "__main__":
    print("📌 FILTRADOR DE CONTACTOS - SOLO 'Valle'")
    print("=" * 50)

    print("1️⃣ Explorando contactos con 'Valle'...")
    explorar_valle()

    print("\n" + "=" * 50)
    print("2️⃣ Aplicando filtro solo para 'Valle'...")
    resultado = filter_valle_only()

    if resultado is not None and not resultado.empty:
        print(f"\n🎉 ¡Proceso completado!")
        print(f"📋 Contactos únicos filtrados: {len(resultado)}")
    else:
        print(f"\n⚠️  No se encontraron contactos con 'Valle' y número válido.")
