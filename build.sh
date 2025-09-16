#!/bin/bash

echo "Building Docker image..."
docker compose build --pull
echo "Building completed!"