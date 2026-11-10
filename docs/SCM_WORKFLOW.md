# SCM setup and publishing

## Local creation

1. Create the Python modules, package, dependency declaration and README.
2. Run `python app.py` and `python -m unittest discover -s tests -v`.
3. Commit the starter code on main.
4. Create dev, feature/student-statistics and maint/documentation branches.
5. Tag the tested source commit with annotated tag v1.0.
6. Record the source commit and verification results in the PDF report.

## GitHub publication completed

Authentication succeeded as LOYERINC. The private repository, all four branches,
and v1.0 release are published at https://github.com/LOYERINC/scm-student-manager.
The following commands document the completed publication:

```powershell
gh repo create scm-student-manager --private --source=. --remote=origin --push
git push origin dev feature/student-statistics maint/documentation
git push origin v1.0
gh release create v1.0 --title "Baseline v1.0" --notes-file RELEASE_NOTES.md
```

## Remaining account and group tasks

The main-protection API request returned HTTP 403: "Upgrade to GitHub Pro or
make this repository public to enable this feature." The repository remains
private as required. An account upgrade is needed before retrying protection.

Open repository Settings > Collaborators and invite the actual group members
using their GitHub usernames. Accept invitations from each member's account.
No group member identities were supplied with the assignment.

In Settings > Rules > Rulesets (or Branches > branch protection), target main
and require a pull request with at least one approving review. Activate the
rule and verify it is enforced. Availability depends on the GitHub account's
plan for private repositories; check the settings before claiming completion.
Record screenshots of privacy, collaborators, rule configuration and Release.

## Ongoing changes

Create feature branches from dev; commit and push changes; open PRs into dev.
Use maint branches for corrective changes. Review and test before merging.
Promote dev into main through a reviewed PR. Tag approved stable commits.
Keep an issue for each change and include its identifier in the PR description.

## Baseline and audit

`git show v1.0` identifies the frozen source baseline. Do not move the tag.
The PDF report is added after that tag so its commit-history evidence can
reference an existing commit. `git log --oneline --decorate --all` shows both.
Audit the tag, test output, branches, PR approvals and Release before submission.
