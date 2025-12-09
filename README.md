# Generate_SQL_Files_With_LLM
Generate queries (individual SQL files) to later execute with batch automation using the HANA CLI

uses Python against Azure Cloud OpenAI LLM to generate files.   Once your files are created you can automate the execution of said files with https://github.northgrum.com/WilsoJa1/Eclipse_Execution_Automation




TO-DO:
- all Z tables will need to be manually created 
- how to handle translation ?
  - if you had knowledge of the tables you could have the LLM bake in into the SQL.

- PBI dashboard/report of the aggregate results.  So really the SQL needs to be dropping results into a table for PBI to pick up 
