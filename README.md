# Attention Trainer

A Progressive Web App for training focus and concentration through four scientifically-designed cognitive exercises.

**Live:** https://gcicc.github.io/attention-trainer/

## Features

### Four Core Exercises

1. **Focus Lock** (60 seconds)
   - Track a slowly moving dot
   - Tap when its color changes (random intervals 3-8s)
   - Measures: Reaction time (ms), accuracy (%), false alarms
   - Score formula: Accuracy (50%) + Speed (30%) - Penalties (20%)

2. **Visual Search** (10 rounds, progressive difficulty)
   - Find a target symbol (★) among distractors
   - Grid grows from 6 to 25+ items per round
   - Measures: Time per round, consistency across rounds
   - Score formula: 100 - (avg_time / 100)

3. **Sustained Attention** (90 seconds)
   - Numbers flash on screen (1 per second)
   - Tap ONLY for odd numbers (avoid even numbers)
   - Measures: Accuracy (%), false alarm rate, missed detections
   - Score formula: Accuracy (70%) - False Alarms (30%)

4. **Peripheral Vision** (15 rounds)
   - Fixate center dot
   - Brief flashes appear at screen edges
   - Tap the quadrant where flash occurs
   - Measures: Detection accuracy (%), reaction time
   - Score formula: Detection accuracy as percentage

### Scoring & History

- Each exercise scored 0–100
- **Overall Focus Score**: Average of all recent exercise scores
- **7-Day Chart**: Bar graph showing daily average scores
- **localStorage**: All data persists locally on device
- No accounts, no tracking, no cloud sync

## Design System

### Colors
- **Background**: `#0d1117` (dark charcoal)
- **Cards**: `#161b22` (dark gray)
- **Accent**: `#c4a882` (warm sand/gold)
- **Text Primary**: `#e6edf3` (light gray)
- **Text Secondary**: `#8b949e` (muted gray)

### Fonts
- **Display/Headers**: Cormorant Garamond (serif)
- **Body/UI**: Inter (sans-serif)
- Both from Google Fonts, no dependencies

### Dark Theme
- Sand accent for interactive elements and emphasis
- Minimal, readable, WCAG AA compliant

## Installation

### As PWA on iOS/Android
1. Open https://gcicc.github.io/attention-trainer/ on your phone
2. Tap Share → Add to Home Screen
3. App appears as standalone app icon

### Local Development
```bash
# Clone the repo
gh repo clone gcicc/attention-trainer
cd attention-trainer

# Regenerate icons (if needed)
python generate-icons.py

# Serve locally
python -m http.server 8000
# Visit http://localhost:8000
```

## File Structure

```
attention-trainer/
├── index.html              # Single-file app (HTML + CSS + JS)
├── manifest.json           # PWA metadata
├── sw.js                   # Service Worker (offline support)
├── generate-icons.py       # Icon generation script (Pillow)
├── icon-180.png           # Apple touch icon
├── icon-192.png           # Android launcher icon
├── icon-512.png           # Splash screen / large icon
├── .github/workflows/
│   └── pages.yml          # GitHub Pages deployment
└── README.md              # This file
```

## How It Works

### Single-File Architecture
- All HTML, CSS, and JavaScript inline in `index.html`
- No build step, no dependencies (except Google Fonts via CDN)
- Works offline via service worker

### State Management
- Screen switching via class toggles (`.active`)
- Canvas-based exercise rendering
- Touch event listeners for taps

### Data Persistence
```javascript
const data = {
  scores: {
    'focus-lock': number,
    'visual-search': number,
    'sustained-attention': number,
    'peripheral-vision': number
  },
  exerciseHistory: [
    { exercise, score, details, date }
  ]
}
```
Stored in `localStorage['attentionData']`

### Service Worker
- Cache-first strategy for instant load
- Cache name: `attention-v1`
- Offline fallback: "Offline - content not available"

## Development

### Adding a New Exercise
1. Add exercise card to home screen HTML
2. Create exercise screen div with canvas container
3. Add `startExercise()` handler
4. Implement canvas animation and tap logic
5. Call `showResults()` with score and details

### Customizing Design
- Edit CSS variables in `:root` block
- Adjust canvas colors in exercise functions
- Modify icon design in `generate-icons.py`

### Deploying Updates
```bash
# Make changes, test locally
python -m http.server 8000

# Commit and push
git add -A
git commit -m "fix: description"
git push origin master

# GitHub Actions auto-deploys to Pages
```

## Pricing & Distribution

- **Price**: $3.99 one-time purchase (if ported to App Store)
- **Strategy**: PWA validation first, native iOS port later
- **Privacy**: No tracking, no accounts, no data collection
- **License**: Proprietary (Keystone Apps)

## Browser Support

- iOS 14.4+ (Safari PWA capable)
- Android 5.0+ (Chrome PWA capable)
- Desktop browsers (development only)

## Performance

- **Unminified size**: ~43 KB (index.html)
- **Load time**: <1s (service worker cache)
- **Offline**: 100% functional after first visit
- **Memory**: Runs in <20 MB (Canvas + JS)

## Known Limitations

- No cloud sync (localStorage only)
- Single device (no account login)
- No sound (could add Web Audio API later)
- No analytics (privacy-first design)

## Future Enhancements

- Sound/haptic feedback for exercises
- Difficulty levels (easy/medium/hard)
- Daily challenges
- Export/share results as image
- Leaderboard (local only)
- Video tutorials

## Attribution

Built with vanilla HTML/CSS/JavaScript + Canvas API.
Design system inspired by GitHub Dark theme + Prana Suite branding.
Icons generated with Pillow.

---

**Made with focus. Train your attention.**
