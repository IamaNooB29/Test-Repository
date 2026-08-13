#!/bin/bash

if [ -z "$1" ]; then
    echo "Error: no bracnch specified. Usage: ./deploy.sh <branch>"
    exit 1
fi

pull_code() {
    echo "Pulling latest code"
    echo "Target branch: $1"
    git pull origin $1
    if [ $? -eq 0 ]; then
        echo "Pulling code"
    else
        echo "Code Error"
    exit 1
    fi
}

install_deps() {
    echo "Installing dependencies"
    echo "Running: pip install -r requirements.txt (Placeholder)"
    if [ $? -eq 0 ]; then
        echo "Installing dependencies"
    else
        echo "No dependencies required"
        exit 1
    fi
}

restart_service() {
    echo "restarting service"
    if [ $? -eq 0 ]; then
        echo "restarting service"
    else
        echo "no servies to restart"
        exit 1
    fi
}

pull_code "$1"
install_deps
restart_service
