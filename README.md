# Meme Generator - Dockerizirana aplikacija

Spletna aplikacija na osnovi Flask za ustvarjanje memov z zgornjim in spodnjim tekstom.

## Funkcionalnosti
- Nalaganje katerekoli slike (JPG, PNG, GIF, BMP)
- Dodajanje poljubnega zgornjega in spodnjega teksta
- Takojšnje generiranje memov
- Odziven spletni vmesnik
- Docker kontejnerizirana

## Tehnologije
- **Strežniška stran:** Python Flask
- **Obdelava slik:** Pillow (PIL)
- **Kontejnerizacija:** Docker
- **Odjemalska stran:** HTML5, JavaScript

## Hitri zagon z Dockerjem

### 1. Zgradi Docker sliko:
```bash
docker build -t meme-generator .
