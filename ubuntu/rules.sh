#!/bin/bash

# Flush
ufw --force reset

# Default policies
ufw default deny incoming
ufw default allow outgoing

# Allow SSH
ufw allow 22/tcp

# Allow backend ONLY from proxy
ufw allow from 10.10.10.20 to any port 8080 proto tcp

# Enable firewall
ufw --force enable
