# Droprates und Metin-Drops

Auf PhaseOne sind Metin-Drops bewusst selten. Gute Ausrüstung soll etwas Besonderes bleiben.

## Was Metinsteine droppen

Jeder Metin hat ein Waffen-Los: Mit der angegebenen Chance fällt genau eine Waffe (+0). Sie passt zur Stufe des Steins, also Stufe des Steins minus 10 bis Stufe des Steins. Dazu kommt Material mit kleinen Chancen. Geiststeine und Yang droppen wie gewohnt.

| Metins | Waffe | Material je Kill |
|---|---|---|
| Stufe 5–25 | 1 von 15 Kills | Segensschriftrolle 0,5 % |
| Stufe 30–50 | 1 von 20 | Segensschriftrolle 1 %, Magischer Stein 0,25 % |
| Stufe 55–70 | 1 von 25 | Segensschriftrolle 1,5 %, Magischer Stein 0,5 %, Gegenstand verzaubern 0,5 % |
| Stufe 75–85 | 1 von 40 | Segensschriftrolle 2 %, Magischer Stein 0,75 %, Verzaubern 1 %, Verstärken 0,5 %, Schriftrolle des Drachen 0,1 % |
| Stufe 95–120 | 1 von 60 | Segensschriftrolle 2,5 %, Magischer Stein 1 %, Verzaubern 2 %, Verstärken 1 %, Segenskugel 0,25 %, Schriftrolle des Drachen 0,2 % |
| Metin-Farm (Jeon-Un, Finsternis, Glut) | 1 von 40 bzw. 60 | siehe [Metin-Farm](Metin-Farm.md) |

### Garantie bei Metins der Stufe 90 bis 99

Jeon-Un, Metin der Finsternis und Metin der Glut droppen bei jedem Kill:

- genau einen Bonus-Gegenstand: Gegenstand verzaubern (Boni 1–5 ändern) 40 %, Gegenstand verstärken (Bonus 1–5 hinzufügen) 30 %, Gegenstand verzaubern(+) (6./7. Bonus ändern) 18 %, Gegenstand verstärken(+) (6./7. Bonus hinzufügen) 12 %
- mit 1 % eine Perle (Weiße, Blaue oder Blutrote Perle), sonst 5 Muscheln

Die Garantie hängt nicht von den Rates ab. Die Drops aus der Tabelle oben kommen noch dazu.

Dunkeldrachen-, Zodiak- und Kyanit-Waffen kommen nur aus Metins ab Stufe 95 und sind dort zehnmal seltener als die übrigen Waffen.

Bist du mehr als 15 Stufen über dem Stein, sinkt die Dropchance (außer auf der Metin-Farm).

## Rates im Team ändern (GM)

Die Rates sind Server-Einstellungen. Sie gelten auf allen Channels und bleiben nach einem Neustart erhalten. 100 bedeutet normal, erlaubt sind 0 bis 1000.

| Befehl | Wirkung |
|---|---|
| `/rates` | zeigt alle aktuellen Werte |
| `/rates exp 200` | EXP von Monstern |
| `/rates item 150` | Item-Drop aller Gegner |
| `/rates metin 50` | Item-Drop nur von Metinsteinen |
| `/rates boss 200` | Item-Drop nur von Bossen |
| `/rates mob 100` | Item-Drop nur von normalen Monstern |
| `/rates gold 200` | Yang-Menge |
| `/rates goldpct 200` | Yang-Dropchance |
| `/rates mobdam 100` | Schaden der Monster |
| `/rates userdam 100` | Schaden der Spieler |
| `/rates reset` | alles zurück auf 100 |

Der Item-Drop ergibt sich aus `item` mal dem Wert der Kategorie. Beispiel: `item 200` und `metin 50` ergeben bei Metins den normalen Drop, bei allen anderen Gegnern den doppelten.

Kurzfristige Events laufen weiter über das Event-Fenster (F8), siehe [Events](Events.md). Ein Reich-Bonus geht mit `/priv_empire <reich> 1 <prozent> <stunden>` (1 = Item-Drop).

## Für Admins

- Droptabelle: `share/mob_drop_item.txt`. Bei `drop` ist der Wert / 4 die Chance in % je Kill, bei `kill` fällt ein Gegenstand je `kill_drop` Kills, die vierte Spalte ist das Gewicht.
- Nach einer Änderung ingame `/reload m` eingeben, ein Neustart ist nicht nötig.
