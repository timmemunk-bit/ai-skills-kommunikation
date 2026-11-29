---
name: tone-og-framing
description: Analyserer tonen og framingen i mediedækningen af en organisation, fra positiv, neutral og negativ til følelsesmæssig intensitet vægtet efter mediets autoritet, forskelle mellem erhvervsmedier og nyhedsmedier, og de sproglige rammer, metaforer og begreber journalisterne bruger. Brug den, når nogen siger "sentimentanalyse", "hvordan omtales vi", "tonen i dækningen", "framing-analyse", "hvilke metaforer bruges om os", "er omtalen negativ", "emotion-weighted sentiment".
titel: Tone, følelser og framing
omraade: Mediemåling
nr: 182
kilde: Prompt-bibliotek om strategisk medieovervågning (niveau 1: tone og framing, niveau 2: følelsesvægtet tone)
---

# Tone, følelser og framing

Automatisk sentiment fra overvågningsværktøjer tager ofte fejl af ironi, dansk sprog og nyhedsgenren. En nyhed om en fyringsrunde er ikke negativ omtale af organisationen, hvis den er saglig. Derfor bygger analysen på læsning og faste kriterier.

## Input
Artikeltekster eller resumeer med medie og dato. Hvis værktøjets automatiske sentiment er med, behandles det som et udgangspunkt, der tjekkes.

## Trin 1: Kodningsregler
Skriv kriterierne, før der kodes:
- Positiv: organisationen fremstilles som kompetent, ansvarlig eller med resultater.
- Neutral: faktuel omtale uden vurdering.
- Negativ: kritik, fejl, konflikter eller tvivl om organisationen.
- Blandet: begge dele.
Kod tonen over for organisationen, ikke emnets tone.

## Trin 2: Tone og intensitet
- Fordeling positiv, neutral, negativ, blandet. Tjek at det giver totalen.
- Intensitet fra -2 til +2 pr. omtale for at skelne mild kritik fra alvorlig.
- Følelser, der går igen: tillid, frygt, vrede, begejstring, med korte eksempler.
- Vægtet tone: gang intensitet med en medievægt (fx 1 til 3 efter en fast liste) og tag gennemsnittet. Skriv vægtene. Se skill'en om PR-KPI'er, hvis den findes.

## Trin 3: Negative historier
Hvad kendetegner dem tematisk? Hvem er kilderne? Er det én sag eller et mønster?

## Trin 4: Framing
- Hvordan fremstilles organisationen i erhvervsmedier sammenlignet med nyhedsmedier og lokale medier?
- Hvilke rammer bruges: skandale, konflikt, fejl, systemproblem, succes, menneskelig historie?
- Hvilke ord, metaforer og begreber går igen om os? Citér korte eksempler.
- Hvilken rolle har organisationen: aktør, offer, skurk, ekspert, bipersonen?

## Output
Konklusion, fordelingstabel, eksempler, mønstre og tre anbefalinger. Markér alle vurderinger VURDERING, og beskriv usikkerheden.

## Regler
- Citér kort. Gengiv ikke hele artikler.
- Påstå ikke, hvad journalister mener eller har til hensigt.

<!-- FAELLES -->
