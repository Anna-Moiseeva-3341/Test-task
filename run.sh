#!/bin/bash

echo "Running target and server containers"
docker compose up --remove-orphans --abort-on-container-exit
docker compose down
