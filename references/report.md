# Report template

```markdown
## Round N (date, who asked, product version)

### Summary
- What was measured (screens, tabs, languages, widths, personas) and what passed (zero counts).
- Top 5–7 issues by score, each with its code.
- Fixes to do first; which need approval (new features).

### Decisions for you
- Choices the review made without asking, and what changes if they are wrong. Ask for a yes or no.

### 0. Who was considered
- App profile answers, number of archetypes selected of 188, groups left out and why (`SELECTION.md`).

### 1. Measured facts (layer 3)
| Quantity | Count | Where |

### 2. Issues (score = sum of weights of affected personas)
| Code | Issue | Personas | Score | Use | Risk | Evidence |

### 2b. Passed and not checked
- Passes with what they do not show; codes nobody checked (unknown, not fine).
- Control run: which fault was used, how many runs noticed it.
- Predictions against the outcome; spot checks repeated by hand.

### 3. Fixes (estimates)
| Fix | Change | Issues | Effort |

### 4. Improved since the last round

### 5. Limits
- Personas are hypotheses, not real users.
- What was not measured; which values are assumptions.
```

ToDo table when asked: split fixes into "wording and display (no approval needed)" and "new features (approval needed)"; columns order, fix, issues (score), effort, status.
