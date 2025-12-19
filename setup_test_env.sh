#!/bin/bash

echo "=================================================="
echo "Setting Up Vulnerable Test Environment"
echo "For IoT Security Scanner Demo"
echo "=================================================="
echo ""

echo "[1/3] Starting SSH service..."
sudo systemctl start ssh
sudo systemctl status ssh --no-pager | grep "Active:"

echo ""
echo "[2/3] Creating test user with weak password..."
sudo useradd -m -s /bin/bash admin 2>/dev/null || echo "User 'admin' already exists"
echo "admin:admin" | sudo chpasswd
echo "✓ Created user: admin / password: admin"

echo ""
echo "[3/3] Starting HTTP server on port 8080..."
python3 -m http.server 8080 > /dev/null 2>&1 &
HTTP_PID=$!
echo "✓ HTTP server running on port 8080 (PID: $HTTP_PID)"

echo ""
echo "=================================================="
echo "Test Environment Ready!"
echo "=================================================="
echo ""
echo "Services running:"
echo "  • SSH on port 22 (credentials: admin/admin)"
echo "  • HTTP on port 8080"
echo ""
echo "Now run your scanner:"
echo "  ./scan.sh 127.0.0.1/32"
echo ""
echo "To cleanup after demo:"
echo "  ./cleanup_test_env.sh"
echo ""
echo "PID: $HTTP_PID" > /tmp/scanner_test_http_pid
