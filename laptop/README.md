# Training on a Windows laptop

Runs several robots at once inside Linux for Windows (WSL), with the same software versions as Colab. No GPU and no GitHub key needed.

1. Install WSL with Ubuntu (`wsl --install -d Ubuntu`) and restart.
2. Download this folder and double-click `START.bat`. The first start downloads the tools once.
3. Enter how many robots to train at the same time. Closing the window stops the runs; the next start goes on from the last save.

`run_laptop.py` holds the queue. At the moment it contains the four robots of E13b, which are finished. To train others, change `QUEUE` at the top of the file. Finished robots land in `laptop/results/`.

On a Ryzen 7 5800HS, four robots in parallel took about 1.5 to 2 hours for 600,000 moves each. The same robot trained on Colab and on the laptop gave nearly the same result (E11 `alarm` seed 0: 17.7% and 17.9% cheating at high trust).
