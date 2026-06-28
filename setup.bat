@echo off

mkdir config
mkdir core
mkdir db
mkdir modules
mkdir ui
mkdir data

type nul > app.py
type nul > run.py
type nul > requirements.txt
type nul > README.md
type nul > .gitignore

type nul > config\settings.py
type nul > core\logger.py
type nul > core\file_utils.py
type nul > db\connection.py
type nul > modules\parser_base.py
type nul > modules\export_base.py
type nul > ui\dashboard.py
type nul > data\.gitkeep

echo DONE - Project created
pause