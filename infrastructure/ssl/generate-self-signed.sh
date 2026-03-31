#!/usr/bin/env bash
set -euo pipefail
DOMAIN="${1:-sotset.local}"
CERT_DIR="$(dirname "$0")/certs"
mkdir -p "$CERT_DIR"
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout "$CERT_DIR/sotset.key" -out "$CERT_DIR/sotset.crt" -subj "/C=RU/ST=Moscow/L=Moscow/O=SotSet/CN=$DOMAIN" -addext "subjectAltName=DNS:$DOMAIN,DNS:*.$DOMAIN,IP:127.0.0.1"
echo "Certificates generated in $CERT_DIR"
