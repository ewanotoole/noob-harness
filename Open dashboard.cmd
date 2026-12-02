@echo off
setlocal
where py >nul 2>&1
if errorlevel 1 goto python
py -3 -B "%~dp0dashboard.py"
goto finish
:python
python -B "%~dp0dashboard.py"
:finish
if errorlevel 1 pause
