#!/bin/bash
# 1. Create an EMPTY public repo named my-first-project on github.com/new
# 2. Edit the two values below, then run: bash push.sh
EMAIL="your-verified-github-email"
USER="nagcharan6666"

git init -b main
git config user.email "$EMAIL"
git config user.name "$USER"
git add todo.py test_todo.py .gitignore && git commit -m "Add to-do CLI and test"
git add README.md && git commit -m "Add README"
git remote add origin "https://github.com/$USER/my-first-project.git"
git push -u origin main
