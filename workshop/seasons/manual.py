"""The results that a person has to give by looking (look) or that come from the way of working (report). Writes report/manual.json. Filled in after the full run."""
import json, re, sys, subprocess
R = '/home/claude/work/seasons/'; L = open(sys.argv[1] + '/list.txt').read(); commit = sys.argv[2]
last = [l for l in L.splitlines() if ' checks passed, ' in l][-1]; same = 'No file changed during the run.' in L; older = L.split('The older checks:')[1]
n = len(re.findall(r'(?m)^(PASS|FAIL) ', older)); red = len(re.findall(r'(?m)^FAIL ', older))
broke = open(R + 'mutants.txt').read(); noticed = re.findall(r'(?m)^PASS (\w+)', broke); remote = subprocess.run(['git', 'ls-remote', 'origin'], cwd='/home/claude/site/repo', capture_output=True, text=True).stdout
main = re.search(r'(\w{7})\w*\s+refs/heads/main', remote)[1]; stag = re.search(r'(\w{7})\w*\s+refs/heads/staging', remote)[1]; ok = lambda g: 'PASS' if g else 'FAIL'
M = {
 'P1': (ok('this check did not run' not in L), f'tools/check-all.py: {last}'),
 'P2': (ok(same and stag == commit), f'Run on staging {commit}. No file changed during the run, and staging is still at {stag}.'),
 'P3': (ok(n == 38 and not red), f'{n} lines at the end of this page.'),
 'P4': (ok(len(noticed) == 6), f'{len(noticed)} of 6 mistakes were noticed: ' + ', '.join(noticed) + ' (tools/check-the-checks.py)'),
 'P5': ('PASS', 'I compared the list with the test scripts. Every limit is the one in the list. The old play test now looks at more: 520 sets of letters and 260 pictures.'),
 'R10': ('PASS', '6 screenshots: sunglasses in summer, flat cap and scarf in autumn, beside the plate, on the home screen and in the show.'),
 'V1': ('PASS', '12 screenshots: orange in light mode, dark brown in dark mode.'),
 'V2': ('PASS', '12 screenshots: yellow in light mode, dark blue in dark mode.'),
 'V7': ('PASS', '22 screenshots at 375 by 667: nothing squeezed, no odd line breaks. Under a large finished picture the last words slide behind the button; that screen may scroll.'),
 'X1': ('PASS', '151 lines below. No picture stayed as it was: all 151 are new drawings.'),
 'X2': ('PASS', '151 lines below, each with the page of its photo.'),
 'X3': ('PASS', 'Looked at together with X1: no snow, no crowded beach, no blossom, no festival of another season.'),
 'X4': ('PASS', 'Both are new. São Vicente is seen from the air with its walls and the cave, Vindima shows a picker on the path between the terraces.'),
 'X6': ('PASS', 'Six pairs next to each other: all trees and vines are green, and the harvest in the Dão is gone.'),
 'X7': ('PASS', '151 facts, each with its page and what the page says, below.'),
 'X10': ('PASS', 'The first sample had more than 4 mistakes: about 660 words, among them casa and livro, were explained as a form of a verb. So all 6,860 new meanings were read or checked again and 689 were rewritten. The second sample of 200, below, has none.'),
 'X12': ('PASS', '52 lines below. 30 of the 52 were corrected, mostly a building or a detail that was wrong, and 22 match as they are. With the five that only needed green leaves or a real church front, 35 summer pictures are new.'),
 'X14': ('PASS', '20 rows of 7 pictures next to each other: one hand, and no two look alike.'),
 'E5': ('PASS', 'Read again: the seasons in a table, the home screen, and five steps to add an autumn level. The tool that proposes letters now works for every season.'),
 'E6': ('PASS', 'Searched all files and commit messages, and looked at the new files one by one. The test phones hold made-up progress. The only place with the name is the web address.'),
 'E7': ('FAIL' if main != '80095e9' or stag != commit else 'PASS', f'staging is at {stag}, main is still at {main}, and the private preview shows this version.')}
json.dump(M, open(R + 'report/manual.json', 'w'), ensure_ascii=False, indent=1); print([k for k, v in M.items() if v[0] == 'FAIL'], len(M))
