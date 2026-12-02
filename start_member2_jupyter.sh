#!/bin/bash
set -e

cd "$(dirname "$0")"

source .venv/bin/activate

export JAVA_HOME="$(brew --prefix openjdk@17)/libexec/openjdk.jdk/Contents/Home"
export PATH="$JAVA_HOME/bin:$PATH"

echo "===== PROJECT ENVIRONMENT ====="
python --version
java -version

echo "===== STARTING JUPYTERLAB ====="
exec python -m jupyterlab --ip=127.0.0.1
