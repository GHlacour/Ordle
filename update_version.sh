#!/bin/bash
# This script updates the version.txt file based on the commit count
# Run this before committing changes

COMMIT_COUNT=$(git rev-list --count main)
echo "1.0.$COMMIT_COUNT" > version.txt

git add version.txt
git commit -m "Update version to 1.0.$COMMIT_COUNT [skip ci]"

echo "Version updated to 1.0.$COMMIT_COUNT and committed"
