# Anki EDN — Réparation et Synchronisation des NID

Réalignez les identifiants uniques (NID) de vos notes EDN en un clic pour garantir la cohérence de vos liens entre cartes, sans altérer votre progression.

> **Note importante** : la réparation NID est désormais **intégrée directement dans `Anki EDN Installer`** (`1167004460`). N'installez ce module autonome (`2135076010`) que si vous n'utilisez pas *Anki EDN Installer*.

---

## Utilisation en 2 étapes

1. Après l'installation et le redémarrage d'Anki, cliquez sur **`Anki EDN > Réparer les NID`**.
2. L'outil scanne votre collection, applique les alignements et affiche un bilan complet (notes mises à jour, déjà conformes ou écarts éventuels).

---

## Garanties de sécurité

- **Intégrité absolue de la progression** : la modification d'un NID remappé ne réinitialise jamais les intervalles FSRS / SM-2, ni les dates de révision, ni l'historique d'étude.
- **Journal d'audit détaillé** : chaque opération est consignée ligne par ligne dans `migration_debug.log` à la racine du dossier de l'add-on.
- **Détection proactive des conflits** : si un identifiant cible est déjà attribué à une note locale différente, l'opération est isolée et signalée sans écrasement.

---

## Format du fichier de mapping (`nid_mapping.txt`)

Pour les administrateurs de deck souhaitant fournir un plan d'alignement personnalisé, placez un fichier `nid_mapping.txt` à la racine de l'add-on :

```text
GUID_ORIGINE,NID_CIBLE
abc123def456,1652841200001
xyz789uva345,1652841200002
```

---

## Installation & Liens

- **AnkiWeb** : `Outils > Greffons > Acquérir des greffons...` → code **`2135076010`**.
- **Site Anki EDN** : [c2su.github.io/Anki_EDN](https://c2su.github.io/Anki_EDN/)
- **Discord** : [discord.gg/2A7zHAEBYt](https://discord.gg/2A7zHAEBYt)
- **Code source** : [github.com/C2SU/Anki_EDN_NID](https://github.com/C2SU/Anki_EDN_NID)
