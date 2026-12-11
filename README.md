# Ordle 🇩🇰

A word guessing game using Danish words.

[![Deploy to GitHub Pages](https://github.com/<your-username>/Ordle/actions/workflows/deploy-pages.yml/badge.svg)](https://github.com/<your-username>/Ordle/actions/workflows/deploy-pages.yml)

## Getting Started

Open the `index.html` file in your web browser to start playing.

## Deploy to GitHub Pages

This repository is configured to automatically deploy to GitHub Pages when you push to the `main` branch.

### Setup Instructions

1. **Enable GitHub Pages** in your repository settings:
   - Go to your repository on GitHub
   - Navigate to **Settings > Pages**
   - Under "Source", select **GitHub Actions**

2. **Wait for deployment**: 
   - Push your changes to the `main` branch
   - The workflow will automatically run and deploy your site
   - Once deployed, your game will be available at:
     `https://<your-username>.github.io/Ordle/`

3. **Access your game**:
   - After the workflow completes, visit your GitHub Pages URL
   - The workflow output will also display the deployment URL

### Manual Trigger

You can manually trigger a deployment by:
- Pushing any change to the `main` branch
- Going to **Actions > Deploy to GitHub Pages** and clicking "Run workflow"

```bash
# On macOS
open index.html

# On Windows
start index.html

# Or just double-click the file in Finder/Explorer
```

## How to Play

1. Guess the 5-letter Danish word
2. Type letters using your keyboard or click the on-screen keyboard
3. Press Enter to submit your guess
4. Press Backspace (⌫) to delete letters

**Color meaning:**
- 🟩 Green: Correct letter, correct position
- 🟨 Yellow: Correct letter, wrong position  
- ⬛ Grey: Letter not in the word

You have 6 attempts to guess the word.

## Customizing the Word List

The game comes with a small sample word list. To make it more interesting, you should add more Danish words.

### Option 1: Edit script.js directly

Open `script.js` and replace the `WORD_LIST` array with your own list of Danish words:

```javascript
const WORD_LIST = [
    'bille',
    'drage',
    'fløde',
    'have',
    // ... add more words here
];
```

**Important:** All words must be:
- Lowercase
- Exactly 5 letters
- Valid Danish words

### Option 2: Use an external word list

1. Create a file named `words.txt` in the same folder
2. Add one Danish word per line
3. Uncomment the `loadWordList()` function call in `script.js`

### Option 3: Download a ready-made word list

Here are some good sources for Danish word lists:

#### Free Online Resources:
- **DSN - Det Danske Sprog- og Litteraturselskab**
  - https://dsn.dk/ordb%C3%B8ger/
  - Official Danish language resources

- **Ordbogen.com**
  - https://www.ordbogen.com/
  - Danish dictionary with word lists

- **GitHub - danish-word-list**
  - https://github.com/dwyl/danish-word-list
  - Open source Danish word list

- ** gitHub - dansk-ord**
  - https://github.com/SteffenVest/dansk-ord
  - Large collection of Danish words

- **Ordregister** (for words in Retskrivningsordbogen)
  - https://ordregister.dk

#### How to extract 5-letter words:

If you download a large word list, you can filter it to 5-letter words using:

**On macOS/Linux:**
```bash
grep '^.....$' danish-words.txt > danish-5-letter.txt
```

**On Windows (PowerShell):**
```powershell
Get-Content danish-words.txt | Where-Object { $_.Length -eq 5 } | Out-File -FilePath danish-5-letter.txt
```

Then copy the words from `danish-5-letter.txt` into your `WORD_LIST` array in `script.js`.

## File Structure

```
wordle-danish/
├── index.html              # Main HTML file
├── style.css               # CSS styling
├── script.js               # Game logic
├── README.md               # This file
└── .github/workflows/
    └── deploy-pages.yml    # GitHub Pages deployment workflow
```

## Danish Keyboard Notes

The on-screen keyboard includes Danish letters:
- **å, æ, ø** are included in their respective positions
- The keyboard layout matches standard Danish keyboards

## Customization

### Change number of attempts
Modify the grid creation in `init()` function in `script.js`:
```javascript
// Change 6 to your desired number of attempts
for (let i = 0; i < 6; i++) {
```

### Change word length
To make the game work with different word lengths:
1. Update the grid columns (change all `5` to your desired length)
2. Update the word filtering logic
3. Update the keyboard if needed

## Troubleshooting

**Problem:** Game says "No 5-letter words found"  
**Solution:** Add words to the `WORD_LIST` array in `script.js`

**Problem:** Unknown word error  
**Solution:** Make sure your guess is in the `WORD_LIST` array

**Problem:** Danish letters not working  
**Solution:** The game supports å, æ, ø. Make sure your word list includes them.

## Browser Compatibility

Tested on:
- Chrome / Edge
- Firefox
- Safari

Works on mobile devices too!

## License

This is a simple game for personal use. Feel free to modify and share.

---

Enjoy playing Ordle! 🎮
