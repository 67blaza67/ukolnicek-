-- Struktura databáze ukázkového IS „Školní knihovna“.

DROP TABLE IF EXISTS ukoly;
DROP TABLE IF EXISTS predmety;


CREATE TABLE IF NOT EXISTS "ukoly" (
	"id" INTEGER NOT NULL,
	"ukol" TEXT NOT NULL,
	"id_predmetu" INTEGER NOT NULL,
	"splneno" TEXT DEFAULT '"nesplněno"' CHECK(splneno in( "splněno","nesplněno")),
	"datum_odevzdani" TEXT CHECK(date(datum_odevzdani) = datum_odevzdani),
	PRIMARY KEY("id"),
	FOREIGN KEY ("id_predmetu") REFERENCES "predmety"("id")
	ON UPDATE CASCADE ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS "predmety" (
	"id" INTEGER NOT NULL,
	"nazev" TEXT NOT NULL,
	"ucitel" TEXT NOT NULL,
	PRIMARY KEY("id")
);
