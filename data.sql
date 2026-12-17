-- Testovací data

INSERT INTO predmety (id, nazev, ucitel) VALUES
    (1, 'Matematika', 'Mgr. Petra Nováková'),
    (2, 'Český jazyk', 'Mgr. Jan Dvořák'),
    (3, 'Informatika', 'Mgr. Eva Svobodová'),
    (4, 'Fyzika', 'RNDr. Pavel Černý');

INSERT INTO ukoly (id, ukol, id_predmetu, splneno, datum_odevzdani) VALUES
    (1, 'Vyřešit lineární rovnice', 1, 'splněno', '2026-12-08'),
    (2, 'Připravit domácí úlohu z trojúhelníků', 1, 'nesplněno', '2026-12-15'),
    (3, 'Napsat charakteristiku literární postavy', 2, 'splněno', '2026-12-09'),
    (4, 'Procvičit pravopis přídavných jmen', 2, 'nesplněno', '2026-12-16'),
    (5, 'Vytvořit jednoduchou webovou stránku', 3, 'splněno', '2026-12-10'),
    (6, 'Dokončit program pro výpočet průměru', 3, 'nesplněno', '2026-12-18'),
    (7, 'Zpracovat laboratorní zprávu o pohybu', 4, 'splněno', '2026-12-11'),
    (8, 'Připravit řešení úloh o setrvačnosti', 4, 'nesplněno', '2026-12-19'),
    (9, 'Opakovat vzorce pro obvod a obsah', 1, 'nesplněno', '2026-12-21'),
    (10, 'Napsat slohovou práci na zadané téma', 2, 'nesplněno', '2026-12-22');
