import pandas as pd
import numpy as np

print("\n" + "=" * 80)
print("3️⃣ FICHIER ITEM_PROPERTIES")
print("=" * 80)

# Lire en chunks pour un grand fichier
chunks = pd.read_csv('data/cleaning/item_properties_donnees_nettoyees.csv', 
                      sep=';', chunksize=50000)

total_rows = 0
total_missing = 0
total_duplicates = 0
itemids = set()
properties = set()

for i, chunk in enumerate(chunks):
    total_rows += len(chunk)
    total_missing += chunk.isnull().sum().sum()
    total_duplicates += chunk.duplicated().sum()
    itemids.update(chunk['itemid'].unique())
    properties.update(chunk['property'].unique())
    
    if i == 0:
        print(f"✓ Nombre de colonnes: {len(chunk.columns)}")
        print(f"Colonnes: {list(chunk.columns)}")
        print(f"⚠️ Valeurs négatives itemid <= 0: {(chunk['itemid'] <= 0).sum()}")
        print(f"\n📝 Top propriétés (premiers 50000 lignes):")
        print(chunk['property'].value_counts().head(15))
    
    if (i + 1) % 5 == 0:
        print(f"  Traité {total_rows:,} lignes...")

print(f"\n✓ Nombre TOTAL de lignes: {total_rows:,}")
print(f"📊 Valeurs manquantes totales: {total_missing}")
print(f"🔄 Doublons totaux: {total_duplicates}")
print(f"🆔 Produits uniques: {len(itemids):,}")
print(f"📝 Types de propriétés uniques: {len(properties)}")

# Vérifier cohérence avec events
print("\n" + "=" * 80)
print("4️⃣ COHÉRENCE ENTRE LES FICHIERS")
print("=" * 80)

events = pd.read_csv('data/cleaning/events_donnees_nettoyees.csv', sep=';')
itemids_events = set(events['itemid'].unique())

missing_in_properties = itemids_events - itemids
print(f"\n🔗 Références croisées (events <-> properties):")
print(f"   ItemIDs en events: {len(itemids_events):,}")
print(f"   ItemIDs en properties: {len(itemids):,}")
print(f"   ItemIDs de events NOT en properties: {len(missing_in_properties)}")
if len(missing_in_properties) > 0 and len(missing_in_properties) <= 20:
    print(f"   Items manquants: {sorted(list(missing_in_properties))[:20]}")
elif len(missing_in_properties) > 20:
    print(f"   Exemples: {sorted(list(missing_in_properties))[:10]}")

print("\n" + "=" * 80)
print("✅ VÉRIFICATION TERMINÉE")
print("=" * 80)
