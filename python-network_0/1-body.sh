#!/bin/bash
# Follows redirects and displays the body only if the final status is 200
curl -sfL "$1"
