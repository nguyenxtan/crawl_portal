# GitHub Setup & Push Instructions

Complete step-by-step guide to push the project to GitHub.

## Prerequisites

1. **GitHub Account** - Create at https://github.com
2. **Git Installed** - https://git-scm.com/downloads
3. **Repository Created** - Create empty repo on GitHub (no README, .gitignore, or license)

---

## Step 1: Configure Git (First Time Only)

Set your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

Verify configuration:
```bash
git config --global user.name
git config --global user.email
```

---

## Step 2: Check Current State

Navigate to project directory:

```bash
cd E:/tannx/CRAWL_TRUYEN
```

Check git status:

```bash
git status
```

You should see something like:
```
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        README.md
        docker-compose.yml
        ...
```

---

## Step 3: Stage All Files

Add all files to staging area:

```bash
git add .
```

Verify files are staged:

```bash
git status
```

You should see:
```
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   README.md
        new file:   docker-compose.yml
        ...
```

---

## Step 4: Create Initial Commit

Create a commit with descriptive message:

```bash
git commit -m "Initial commit: Complete crawl portal project with all features"
```

Or with detailed message:

```bash
git commit -m "Initial commit: Complete crawl portal project

- Categories: fetch and manage story categories
- Stories: crawl with pagination and selection
- Jobs: real-time progress tracking for crawls
- UI: Vietnamese language, responsive design
- API: Complete RESTful endpoints
- Docker: Ready for deployment
- Tests: Comprehensive test scripts included"
```

Verify commit:

```bash
git log
```

You should see:
```
commit [hash]
Author: Your Name <your.email@example.com>
Date:   [date]

    Initial commit: Complete crawl portal project with all features
```

---

## Step 5: Add Remote Repository

Replace `YOUR_USERNAME` and `REPO_NAME` with your GitHub details:

```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

Example:
```bash
git remote add origin https://github.com/nguyenxtan/crawl-truyen.git
```

Verify remote:

```bash
git remote -v
```

You should see:
```
origin  https://github.com/YOUR_USERNAME/REPO_NAME.git (fetch)
origin  https://github.com/YOUR_USERNAME/REPO_NAME.git (push)
```

---

## Step 6: Verify Branch Name

Check your current branch:

```bash
git branch
```

If on `master`, rename to `main` (GitHub default):

```bash
git branch -M main
```

---

## Step 7: Push to GitHub

Push to remote repository:

```bash
git push -u origin main
```

You'll be prompted for authentication:
- **Username**: Your GitHub username
- **Password**: Your GitHub personal access token (not your password!)

**To create a personal access token:**
1. Go to GitHub Settings → Developer settings → Personal access tokens
2. Click "Generate new token"
3. Select scopes: `repo` (full control)
4. Copy the token and use it as password

---

## Step 8: Verify Push

Check that code is on GitHub:

```bash
git log -1
```

Then visit your repository on GitHub:
```
https://github.com/YOUR_USERNAME/REPO_NAME
```

You should see:
- ✅ All files listed
- ✅ README.md displayed
- ✅ Initial commit visible

---

## Complete Command Sequence

Copy and paste this entire sequence (replacing username/repo):

```bash
# Navigate to project
cd E:/tannx/CRAWL_TRUYEN

# Configure git (first time only)
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Check status
git status

# Stage all files
git add .

# Create commit
git commit -m "Initial commit: Complete crawl portal project with all features"

# Add remote
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main

# Verify
git log -1
git remote -v
```

---

## Troubleshooting

### Problem: "Repository already exists"

This means remote already added. Remove it first:

```bash
git remote remove origin
```

Then add correct remote:

```bash
git remote add origin https://github.com/YOUR_USERNAME/REPO_NAME.git
```

### Problem: "Everything up-to-date"

You're already pushed. To update:

```bash
git add .
git commit -m "Update: [describe changes]"
git push
```

### Problem: "fatal: Not a git repository"

Initialize git first:

```bash
git init
```

### Problem: "Authentication failed"

Use personal access token instead of password:
1. Create token at: https://github.com/settings/tokens
2. Copy token
3. When prompted for password, paste the token

### Problem: Large files rejected

GitHub has 100MB file size limit. Check for large files:

```bash
git ls-files --eol | grep -E '\.(log|zip|rar|tar|gz)$'
```

---

## After First Push

For future updates:

```bash
# Make changes
git add .
git commit -m "Feature: describe what changed"
git push
```

---

## Repository Settings (Optional)

On GitHub, configure:

1. **Settings → Main branch** → Set to `main`
2. **Settings → Collaborators** → Add team members
3. **Settings → Pages** → Optional GitHub Pages
4. **Settings → Secrets** → Add environment variables (if using Actions)

---

## Verification Checklist

- [ ] Git configured with name and email
- [ ] All files staged with `git add .`
- [ ] Initial commit created with `git commit`
- [ ] Remote added with `git remote add origin`
- [ ] Branch renamed to `main` (if needed)
- [ ] Pushed to GitHub with `git push -u origin main`
- [ ] GitHub repository shows all files
- [ ] README.md displays on GitHub
- [ ] Latest commit visible in GitHub

---

## Next Steps

After pushing to GitHub:

1. **Add .env.example** (not committing actual .env)
   - Already done! ✅

2. **Setup GitHub Actions** (optional)
   - For automated testing
   - For deployments

3. **Add contributors**
   - Settings → Collaborators

4. **Create issues/discussions**
   - For feature tracking
   - For bug reports

5. **Document in wiki**
   - Development guide
   - Architecture decisions
   - Deployment guide

---

## GitHub Repository URL

After pushing, your repository will be at:

```
https://github.com/YOUR_USERNAME/REPO_NAME
```

Share this URL with:
- Team members
- Documentation
- Portfolio

---

## Example Complete Output

```
$ cd E:/tannx/CRAWL_TRUYEN

$ git config --global user.name "Nguyen Tan"

$ git config --global user.email "tan@example.com"

$ git status
On branch master
Untracked files: (use "git add <file>..." to include in what will be committed)
  .gitignore
  README.md
  ...

$ git add .

$ git commit -m "Initial commit: Complete crawl portal project with all features"
[master (root-commit) 123abc4] Initial commit...
 45 files changed, 5000 insertions(+)

$ git remote add origin https://github.com/tannx/crawl-truyen.git

$ git branch -M main

$ git push -u origin main
Enumerating objects: 45, done.
Counting objects: 100% (45/45), done.
...
To https://github.com/tannx/crawl-truyen.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.

$ git log -1
commit 123abc4...
Author: Nguyen Tan <tan@example.com>
Date:   2024-04-23 12:00:00

    Initial commit: Complete crawl portal project with all features
```

---

## Summary

✅ Git initialized  
✅ Files staged  
✅ Initial commit created  
✅ Remote added  
✅ Branch renamed  
✅ Pushed to GitHub  

**Project is now on GitHub!** 🎉
