# Publishing Part 2 on GitHub without touching Part 1

Goal: Part 1 (prototype, folder `Discover_Kashmir_Website/`) stays exactly as it is; Part 2 goes live next to it in a new folder `Part2/`.

| What | Repository folder | Live address |
|---|---|---|
| Part 1 prototype (unchanged) | `Discover_Kashmir_Website/` | https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Discover_Kashmir_Website/ |
| Part 2 website (content of `src/`) | `Part2/` | https://maheshmalhi112.github.io/Kashmir_Tourism_Website/Part2/ |
| Part 2 documents (PRD, DoD, evaluation, evidence, design) | `part2-docs/` | not a website |
| Part 1 PDF | `part1/` | not a website |

The canonical links, sitemap.xml and robots.txt of this package already point to `/Part2/`. Do not rename the folder.

## Commands (Git Bash or terminal)
```
git clone https://github.com/maheshmalhi112/Kashmir_Tourism_Website.git
cd Kashmir_Tourism_Website
git tag part1-submitted && git push origin part1-submitted   # backup of Part 1
git switch -c part2-final

unzip ~/Downloads/Discover_Kashmir_Part2_Submission_v2.6.zip -d /tmp/p2
mkdir Part2 part2-docs
cp -r /tmp/p2/*/src/. Part2/
cp -r /tmp/p2/*/{PRD.md,DoD.md,EVALUATION.md,AI-LOG.md,README.md,GIT-DEPLOY.md,design,evidence} part2-docs/

git add Part2 part2-docs
git commit -m "Part 2: final website, PRD, DoD, evaluation, evidence"
git push -u origin part2-final
```
Then open a Pull Request `part2-final` → `main` on GitHub and merge. GitHub Pages updates in 1–2 minutes. Nothing in `Discover_Kashmir_Website/` is changed, so Part 1 stays online.

Check before merging: `cd src && python3 server.py 8123`, open http://localhost:8123/ (or run START-WEBSITE.bat).

Undo (if ever needed): `git revert -m 1 <merge-commit>` and push. Part 1 itself is also kept by the tag `part1-submitted`.
