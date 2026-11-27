#!/bin/bash
# Sends a GET request with a custom header and displays the body
curl -sL -H "X-School-User-Id: 98" "$1"
