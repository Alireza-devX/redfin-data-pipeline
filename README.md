# ETL-Pipeline für die Redfin Wohnungsmarktanalyse
Dieses Projekt ist eine automatisierte ETL-Pipeline die als Abschlussprojekt des Data Engineering Moduls entwickelt und implementiert wurde. Der Datensatz, den wir zur Verfügung haben, stammt vom Unternehmen Redfin und enthält Informationen über den US-Immobilienmarkt.

## Projektziel
Dieses Projekt umfasst mehrere Prozesse, die schließlich zum Aufbau einer datenbasierten Architektur auf der Grundlage der Batch Verarbeitung führen den am Ende ist diese Pipeline in der Lage, rohe und umfangreiche Daten in eine strukturierte, bereinigte und optimierte Form für wissenschaftliche Analysen und die Nutzung in Machine Learning Modellen zu konvertieren.

## Kerneigenschaften
- Batch Verarbeitung: die Pipeline bearbeitet den gesamten Datensatz, der über fünf Millionen Einträgen enthält und wird in einem einzigen Durchlauf ausgeführt.

- Optimierung: 
Die Textspalten [ state, state_code, property_type, parent_metro_region ] enthielten mehrfach vorkommende Werte und wurden in den optimierten Datentyp "category" umgewandelt, dies hat zu einer erheblichen Reduzierung des Speicherverbrauchs um über 62% geführt.
Die Datums Spalten wurden ebenfalls vom ineffizienten Typ "object" in den Typ "datetime64" konvertiert, um die Rechenleistung zu erhöhen.

- Projektarchitektur:
Alle Parameter, die für die vollständige Ausführung der Pipeline (wie Data-paths, Spaltennamen und Schwellenwerte) erforderlich sind, sind in einer zentralen Datei "config.yaml" definiert. Dies trägt zur Flexibilität und Maintainability des Codes bei.
Das gesamte Projekt wurde mithilfe von "setup.py" in ein installierbares Python Paket umgewandelt, das die Verwaltung von Abhängigkeiten und den Import von Modulen standardisiert und fehlerfrei macht.

- Docker: Das gesamte Programm und alle seine Abhängigkeiten wurden in einem Docker-Container gebündelt, damit die Pipeline auf jedem System, auf dem Docker installiert ist, einheitlich und fehlerfrei ausgeführt werden kann.

## Entwicklungsprozess
- Qualitätsverbesserung des Projekts:
Ein Modul namens "ConfigManager" wurde entwickelt, das automatisch das Projekt Rootverzeichnis erkennt und alle "Paths" dynamisch generiert, wodurch das Problem, relativer Pfade in unterschiedlichen Umgebungen (z.B. Jupyter vs. Docker) gelöst wurde.

- Finales Datenformat:
Das (Apache Parquet)-Format wurde für die Speicherung der finalen Daten gewählt, um die Ausführung analytischer Abfragen deutlich zu beschleunigen.
Nach erfolgreicher Ausführung wird die bereinigte Ausgabedatei mit dem Namen (redfin_cleaned_v2.2.parquet) im Ordner data/processed/ erstellt.