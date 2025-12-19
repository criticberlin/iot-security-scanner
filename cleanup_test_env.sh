#!/bin/bash

echo "Cleaning up test environment..."

if [ -f /tmp/scanner_test_http_pid ]; then
    HTTP_PID=$(cat /tmp/scanner_test_http_pid | grep PID | cut -d: -f2 | tr -d ' ')
    if [ ! -z "$HTTP_PID" ]; then
        kill $HTTP_PID 2>/dev/null
        echo "✓ Stopped HTTP server"
    fi
    rm /tmp/scanner_test_http_pid
fi

sudo userdel -r admin 2>/dev/null
echo "✓ Removed test user 'admin'"

sudo systemctl stop ssh
echo "✓ Stopped SSH service"

echo ""
echo "Test environment cleaned up!"
