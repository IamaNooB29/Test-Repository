#!/bin/bash
set -euo pipefail

SOURCE_DIR="/home/danis/linux-practice1/automated-backup/source"
DEST_DIR="/home/danis/linux-practice1/automated-backup/backups"

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$DEST_DIR/backup_$TIMESTAMP.tar.gz"

if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: Source directory $SOURCE_DIR does not exist." >&2
    exit 1
fi 

if [ ! -d "$DEST_DIR" ]; then
    echo "Error: Destination directory $DEST_DIR does not exist." >&2
    exit 1
fi

tar -czf "$BACKUP_FILE" "$SOURCE_DIR"

echo "Backup created: $BACKUP_FILE"

find /home/danis/linux-practice1/automated-backup/backups/ -name "*.tar.gz" -mtime +7 -delete

if ! tar -tzf "$BACKUP_FILE" > /dev/null; then
    echo "Error: files are corrupted in Backup"
    exit 1
fi