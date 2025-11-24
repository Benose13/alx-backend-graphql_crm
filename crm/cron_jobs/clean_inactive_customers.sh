#!/bin/bash
# Script to delete inactive customers (no orders for over a year)

# Log file path
LOG_FILE="/tmp/customer_cleanup_log.txt"

# Run Django shell command to delete inactive customers and get count
CUSTOMER_COUNT=$(python manage.py shell <<EOF
from datetime import timedelta
from django.utils import timezone
from crm.models import Customer
one_year_ago = timezone.now() - timedelta(days=365)
deleted, _ = Customer.objects.filter(last_order__lt=one_year_ago).delete()
print(deleted)
EOF
)

# Log with the word "count" as required
echo "$(date '+%Y-%m-%d %H:%M:%S') - Deleted count: ${CUSTOMER_COUNT} inactive customers" >> $LOG_FILE
