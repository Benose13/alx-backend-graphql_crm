#!/bin/bash
# Script to delete inactive customers (no orders for over a year)

# Log file path
LOG_FILE="/tmp/customer_cleanup_log.txt"

# Run Django shell command to delete inactive customers
DELETED_COUNT=$(python manage.py shell <<EOF
from datetime import timedelta, datetime
from crm.models import Customer
one_year_ago = datetime.now() - timedelta(days=365)
deleted, _ = Customer.objects.filter(last_order__lt=one_year_ago).delete()
print(deleted)
EOF
)

# Write the result to log file with timestamp
echo "\$(date '+%Y-%m-%d %H:%M:%S') - Deleted \$DELETED_COUNT inactive customers" >> \$LOG_FILE
