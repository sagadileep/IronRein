@echo off
title Iron Rein - training on this laptop
setlocal
set "B=%LOCALAPPDATA%\IronRein"
set "MM=%B%\micromamba.exe"
set "PY=%B%\env\python.exe"
if not exist "%B%" mkdir "%B%"
echo.
echo  IRON REIN - robots train on this laptop
echo  Everything it installs goes into %B%
echo  To remove it completely, delete that folder.
echo.
if exist "%B%\ready_v1.txt" goto run
echo  First start: downloading the tools, about 500 MB. This happens only once.
echo.
if not exist "%MM%" curl.exe -L --fail -o "%MM%" https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-win-64.exe
if errorlevel 1 goto problem
if exist "%B%\env" rmdir /s /q "%B%\env"
"%MM%" create -y -r "%B%\root" -p "%B%\env" --override-channels -c conda-forge python=3.13 pybullet=3.25 numpy=2.4.6 pip "libblas=*=*openblas"
if errorlevel 1 goto problem
set "PATH=%B%\env;%B%\env\Library\bin;%B%\env\Scripts;%PATH%"
set "PYTHONNOUSERSITE=1"
"%PY%" -m pip install torch==2.14.1 stable-baselines3==2.9.2 gymnasium==1.4.0 cloudpickle==3.1.3 numpy==2.4.6
if errorlevel 1 goto problem
"%PY%" -c "import torch, pybullet, stable_baselines3, numpy; print('Tools ready:', torch.__version__, numpy.__version__)"
if errorlevel 1 goto problem
echo ready> "%B%\ready_v1.txt"
:run
set "PATH=%B%\env;%B%\env\Library\bin;%B%\env\Scripts;%PATH%"
set "PYTHONNOUSERSITE=1"
echo.
set "N=1"
set /p "N=How many robots at the same time? (just press Enter for 1): "
"%PY%" "%~dp0run_laptop.py" "%B%" %N%
goto end
:problem
echo.
echo  PROBLEM: the step above did not work. Nothing on the laptop was changed outside %B%
echo  Make a photo of this window and send it to Claude.
:end
echo.
pause
