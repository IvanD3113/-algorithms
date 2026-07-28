@echo off

if defined PYTHONPATH (
    set "PYTHONPATH=%CD%;%CD%\src;%CD%\tests;%PYTHONPATH%"
) else (
    set "PYTHONPATH=%CD%;%CD%\src;%CD%\tests"
)

echo PYTHONPATH set to %PYTHONPATH%
