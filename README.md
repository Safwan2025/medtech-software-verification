# VerifyLab — MedTech Software Verification

> Part of Safwan Kher Allah's engineering portfolio → **[Portfolio Hub & interactive CV](https://safwan2025.github.io/full-stack-product-engineering-portfolio/ai/cv/)**

A standalone verification learning project demonstrating explicit state transitions, requirements traceability, Qt Test, QML Quick Test, Python fault injection and reproducible CI.

**Educational prototype; synthetic data only. Not clinical validation, regulatory compliance, or medical-device software.**

**[Launch interactive browser demo](https://safwan-medtech-software-verificati-scriptsocean1-8042s-projects.vercel.app)** (JavaScript simulation; native code is built separately.)

## Run
On Ubuntu 24.04:
```sh
sudo apt-get update
sudo apt-get install -y cmake g++ qt6-base-dev qt6-declarative-dev qml6-module-qtquick qml6-module-qttest qml6-module-qtquick-window qml6-module-qtqml-workerscript
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
python3 -m unittest discover -s verification -v
python3 verification/trace.py fixtures/normal.json
python3 verification/trace.py fixtures/corrupted.json  # expected non-zero exit
```

## Interactive demonstration
[Browser verification lab](demo/index.html) lets you apply state transitions and inject a corrupted observation. Its JavaScript oracle is a demonstration, not execution of CTest or Python. 

[Traceability matrix and scope](docs/traceability.md) · [Qt/QML console](https://github.com/Safwan2025/medical-endoscopy-qt-qml) · [Imaging engine](https://github.com/Safwan2025/medical-imaging-engine).

AI-assisted portfolio learning project. Squish automation and integration against a real device are future work, not completed tests.
