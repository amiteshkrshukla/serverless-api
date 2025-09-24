@echo off
:: This script automates the process of pushing changes to your GitHub repository.

echo.
echo ===================================
echo   GitHub Auto-Push Script
echo ===================================
echo.

:: Step 1: Add all changed files to the staging area.
echo [1/3] Adding all files to be tracked...
git add .
echo     Done.
echo.

:: Step 2: Ask the user for a commit message.
echo [2/3] Please enter your commit message below.
set /p commitMessage="Commit Message: "

:: If the user doesn't enter a message, provide a default one.
if "%commitMessage%"=="" set commitMessage="Automated update from script"

echo.
echo     Committing with message: "%commitMessage%"
git commit -m "%commitMessage%"
echo.

:: Step 3: Push the commit to the 'master' branch on GitHub.
echo [3/3] Pushing changes to GitHub...
git push origin master
echo.

echo ===================================
echo   Push complete!
echo ===================================
echo.

:: Keep the window open to see the results.
pause
