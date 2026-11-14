# Exercices XML — DTD interne & externe, XSD

Cahier d'exercices aligné sur le cours **Cours_XML_Explication_Detaillee.pdf**,
en s'arrêtant au **Chapitre 2 de la L2 (XML Schema / XSD)** comme demandé.

## Périmètre couvert

| Partie | Contenu | Points du cours |
|---|---|---|
| A | DTD interne | L1 Ch.6 §1–§10 (+ Ch.5 bien formé/valide) |
| B | DTD externe | L1 Ch.6 §4 (+ entités externes, L2 Ch.1 §3) |
| C | XSD | L2 Ch.2 §1–§13 |
| D | Synthèse / examen type | L1 Ch.6 + L2 Ch.2 |

**Exclus (L2 Ch.3 et suivants) :** XPath, XSLT, DOM/SAX, PHP/Java, SOAP/WSDL.

## Contenu

- **`Exercices-XML-DTD-XSD-Corrige.pdf`** — le cahier complet **avec tous les corrigés**
  dépliés (16 pages, signets, prêt à imprimer).
- **`Exercices-XML-DTD-XSD-Sans-Corrige.pdf`** — la version à rendre (8 pages, sans corrigés).
- **`index.html`** — cahier interactif complet : 17 exercices, QCM cliquables,
  corrigés repliables, boutons « Copier », impression/PDF, liens de téléchargement.
  Ouvrir dans un navigateur (aucune connexion requise).
- **`corriges/`** — solutions validées (`.xml`, `.dtd`, `.xsd`).
  Tous les fichiers ont été testés avec `lxml` (validation DTD + XSD) :
  4/4 DTD valides, 4/4 XSD valides.
- **`exemples-a-deboguer/`** — fichiers volontairement invalides
  (Ex. 4 : 3 erreurs de validité ; Ex. 15 : 1 valide + 5 invalides)
  pour t'entraîner à lire les messages du validateur.
- **`build_pdf.py`** — régénère les deux PDF depuis `index.html`
  (`python3 build_pdf.py`, nécessite `pymupdf`).

## Valider tes propres fichiers

```bash
# DTD externe
xmllint --noout --dtdvalid stock.dtd stock.xml

# XSD
xmllint --noout --schema catalogue.xsd catalogue.xml
```

Ou avec VS Code (extension XML) : les erreurs s'affichent directement dans l'éditeur.

## Thèmes du cours repris

Bibliothèque/livres, catalogue & stock de produits, étudiants, clients
(Jean, Libreville) — exactement les exemples du syllabus.
