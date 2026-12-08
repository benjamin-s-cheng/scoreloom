# scoreloom layout

```
data/cases.json          the checked-in set
scoreloom/bot.py         the bot under test
runner                   calls the bot
judge                    token F1 + must_include
report                   sqlite of runs
suite                    precision, recall, refusal, slices, compare, gate
data/variants/taught.json  a bot that knows the shift key, for the diff
```

`compare_runs` is how I see a change that fixes one row and breaks another. The gate on the current bot allows one failure. That failure is the shift-key case. The taught variant should clear it without regressing the other two.

Slices are by `tag` on the case. The shipped cases are all notes. Policy cases live in the suite tests until I promote them.
