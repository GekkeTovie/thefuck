@echo off
rem The Fuck for cmd.exe.
rem
rem No `setlocal` here on purpose: it localizes the current directory too, so a
rem corrected `cd` would be undone at the end of this script. The corrected
rem command is written to a temporary batch file and run with `call`, which
rem executes it inside this console, so `cd` and `set` stick.
set "TF_OLD_PYTHONIOENCODING=%PYTHONIOENCODING%"
set "PYTHONIOENCODING=utf-8"
set "TF_SHELL=cmd"

if "%TF_ALIAS%"=="" set "TF_ALIAS=fuck"

set "TF_PREVIOUS=%TF_PREV_COMMAND%"
if not defined TF_PREVIOUS (
    for /f "usebackq delims=" %%L in (`doskey /history`) do (
        echo %%L | findstr /b /i /c:"fuck" >nul || set "TF_PREVIOUS=%%L"
    )
)

if not defined TF_PREVIOUS (
    echo The Fuck: could not find the previous command 1>&2
    exit /b 1
)

rem In the release zip thefuck.exe sits next to this file, so it also works
rem before a new terminal picks up the updated PATH.
set "TF_EXE=%~dp0thefuck.exe"
if not exist "%TF_EXE%" set "TF_EXE=thefuck"

set "TF_OUTPUT=%TEMP%\thefuck-%RANDOM%%RANDOM%.cmd"
call "%TF_EXE%" "%TF_PREVIOUS%" THEFUCK_ARGUMENT_PLACEHOLDER %* > "%TF_OUTPUT%" 2>nul
set "TF_STATUS=%ERRORLEVEL%"

if not exist "%TF_OUTPUT%" exit /b %TF_STATUS%
for %%F in ("%TF_OUTPUT%") do if %%~zF==0 (
    del "%TF_OUTPUT%" >nul 2>nul
    exit /b %TF_STATUS%
)

call "%TF_OUTPUT%"
set "TF_STATUS=%ERRORLEVEL%"
del "%TF_OUTPUT%" >nul 2>nul

set "PYTHONIOENCODING=%TF_OLD_PYTHONIOENCODING%"
exit /b %TF_STATUS%
