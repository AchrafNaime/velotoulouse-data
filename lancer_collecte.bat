@echo off
rem Lance la collecte VeloToulouse en arriere-plan (sans fenetre)
cd /d "C:\Users\ACER\OneDrive\Desktop\velotoulouse-data"
start "" "C:\Users\ACER\AppData\Local\Python\pythoncore-3.14-64\pythonw.exe" fetch.py
