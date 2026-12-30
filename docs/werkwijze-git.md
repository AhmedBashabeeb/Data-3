# Werkwijze: van clonen tot pull request

Stap voor stap, voor Mac en Windows. Op Windows gebruik je **PowerShell** of **Git Bash**. Dit is dezelfde werkwijze als bij DataLab.

## 1. Eenmalig: programma's installeren

### Git

- **Mac:** open Terminal en typ `git --version`. Als git er nog niet is, vraagt macOS of je het wilt installeren.
- **Windows:** installeer [Git for Windows](https://git-scm.com/download/win) met de standaardinstellingen.

Stel je naam en e-mail in (hetzelfde e-mailadres als op GitHub, zodat je commits op jouw naam staan):

```bash
git config --global user.name "Voornaam Achternaam"
git config --global user.email "jij@voorbeeld.nl"
```

### uv

- **Mac** (Terminal):

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

- **Windows** (PowerShell):

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

Open daarna een nieuwe terminal en controleer met `uv --version`. Python hoef je niet zelf te installeren: uv haalt Python 3.13 op.

## 2. Eenmalig: clonen en klaarzetten

```bash
git clone https://github.com/AhmedBashabeeb/Data-3.git
cd Data-3
uv sync
uv run nbstripout --install --attributes .gitattributes
```

Vraag Ahmed om toegang als je nog geen lid bent van de repo.

Maak daarna je eigen `.env`:

- Mac of Git Bash: `cp .env.example .env`
- PowerShell: `Copy-Item .env.example .env`

Vul je sleutels in en controleer:

```bash
uv run pytest    # alle tests moeten slagen
git status       # .env mag hier NIET tussen staan
```

## 3. Elke taak: van branch tot pull request

### a. Begin met de nieuwste versie van `main`

```bash
git switch main
git pull
uv sync
```

### b. Maak een branch voor je taak

```bash
git switch -c taak/beeldfeatures
```

### c. Werk en commit

```bash
git status
git add src/muziek/beeld.py tests/test_beeld.py
git commit -m "Helderheid en contrast van hoezen toegevoegd"
```

Gebruik liever geen `git add .`, zodat je niet per ongeluk iets meeneemt wat er niet in hoort.

Heb je een package nodig?

```bash
uv add scikit-image
git add pyproject.toml uv.lock
```

### d. Push je branch

```bash
uv run pytest
git push -u origin taak/beeldfeatures
```

Daarna is `git push` genoeg.

### e. Open een pull request

1. Ga naar de repo op GitHub en klik op **Compare & pull request**.
2. Controleer dat **base** `main` is en **compare** jouw branch.
3. Vul het template in.
4. Kies rechts bij **Reviewers** een teamgenoot.
5. Klik op **Create pull request**.

### f. Review en merge

- De reviewer leest de wijzigingen en kiest **Approve** of **Request changes**.
- Snap je iets niet? Vraag het in de PR. De eindtoets gaat ook over deze code.
- Iets aanpassen doe je op dezelfde branch: commit en `git push`.
- Na goedkeuring: **Merge pull request** en daarna **Delete branch**.

### g. Opruimen

```bash
git switch main
git pull
git branch -d taak/beeldfeatures
```

## 4. Je branch bijwerken als `main` veranderd is

```bash
git switch main
git pull
git switch taak/beeldfeatures
git merge main
```

Bij een conflict zegt git in welke bestanden het zit. Los het op (VS Code helpt hierbij), en daarna:

```bash
git add <bestand>
git commit
git push
```

## 5. Veelvoorkomende problemen

| Probleem | Oplossing |
|---|---|
| `uv: command not found` | Open een nieuwe terminal na het installeren van uv. |
| `OntbrekendeSleutel` | Vul de genoemde sleutel in je `.env` in. |
| Notebook vindt een package niet | Kies in VS Code de kernel uit `.venv` en draai `uv sync`. |
| Je hebt per ongeluk op `main` gewerkt (nog niet gecommit) | `git switch -c taak/naam`: je wijzigingen gaan mee. |
| Er staat data of `.env` in `git status` | Niet committen. Vraag het in de groep. |
| Je hebt een sleutel gecommit | Trek hem meteen in bij de aanbieder en maak een nieuwe. Meld het in de groep. |
