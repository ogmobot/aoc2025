// Puzzle Database
// Each puzzle has: id, input, hash1 (SHA-256 of answer1), hash2 (SHA-256 of answer2)
// You will replace these with your actual precomputed puzzles
const PUZZLES =
[
  {
    "input": "281474976710737",
    "hash1": "80ff7f453c9f7282f643b4cede34a79c91cabdea188353cf56d764615c98978f",
    "hash2": "e19b74c1df1ff40b2b943c94ec7921983798f89af83bea29f3ccb3ce3dddca60"
  },
  {
    "input": "281474976710753",
    "hash1": "b151688e4d7c4e3489fc4c345f2a224438be264c9a9c7b500c0fbfbc856feaf4",
    "hash2": "ae328d6a62bdc6034a70dc3cbefc12eece9d104b4f9a50e55e1e3e917fa5bf9a"
  },
  {
    "input": "281474976710761",
    "hash1": "aa8015394fa011c91f1938807f3657a8a2d29ea11d2f9122ff467d0874abe957",
    "hash2": "dc6553ab3a524b64dd78c72f94b5a45c588b6d79174d6f53945a1d6c2f0b9c84"
  },
  {
    "input": "281474976710773",
    "hash1": "1c1b635920ec87317c5e6b59b92b47ec8c73565c8ad6ff1f857cee9edd058851",
    "hash2": "521bac022c92b4cede568f45399b99a296392e86a96a471cfe15a7d93584192e"
  },
  {
    "input": "281474976710809",
    "hash1": "7f1823d3984f7f0d34c28df411b08a36495883bac90f652663b7b94c20e035b8",
    "hash2": "693fddc61dfacc18714d08e812c5107d55fb639b321156a2cb5ea7bd801a6cee"
  },
  {
    "input": "281474976710821",
    "hash1": "46dd0a6edbde4ac5c9c9ce411c16de1f13f98704cccf9c2d61026e1d469882a7",
    "hash2": "8f32422dc55fb57779152e35ca3c5400dad29131a4127e157fce687da0eb92e4"
  },
  {
    "input": "281474976710825",
    "hash1": "9a16ce8e07ea58329a03985dda9ce57b7d086f3e237b553b4c3b2a089125d122",
    "hash2": "5781e0e0e81ddf83c116fc176ff3cf12a0f76052e6c0ddaaaeb199d5ba5394a8"
  },
  {
    "input": "281474976710841",
    "hash1": "87f75f88beae9d7d5a7b6c6306f51b7022bbfc89b3af837aa4af74cfadcd5887",
    "hash2": "15a65476546bc7363265690988271eaa98c1de6896ac51403a6bffea7f3b5fb7"
  }
];

// DOM Elements
let currentPuzzle = null;

// Initialize the page
document.addEventListener('DOMContentLoaded', function() {
    
    // Load a random puzzle
    loadRandomPuzzle();
    
    // Event listeners
    document.getElementById('submit-one').addEventListener('click', submitAnswerOne);
    document.getElementById('submit-two').addEventListener('click', submitAnswerTwo);
    
    // Allow Enter key to submit answers
    document.getElementById('answer-one').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') submitAnswerOne();
    });
    
    document.getElementById('answer-two').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') submitAnswerTwo();
    });
});

// Load a random puzzle from the database
function loadRandomPuzzle() {
    // Reset UI
    resetUI();
    
    // Select random puzzle
    const randomIndex = Math.floor(Math.random() * PUZZLES.length);
    currentPuzzle = PUZZLES[randomIndex];
    
    // Update display
    document.getElementById('puzzle-input').textContent = currentPuzzle.input;
    
    // Clear inputs and hints
    document.getElementById('answer-one').value = '';
    document.getElementById('answer-two').value = '';
    clearHints();
    
    console.log(`Loaded puzzle with input: ${currentPuzzle.input}`);
}

// Reset UI to initial state
function resetUI() {
    // Hide part 2 and success message
    document.getElementById('part-two').classList.add('hidden');
    document.getElementById('success-message').classList.add('hidden');
    
    // Reset status indicators
    // document.getElementById('part-one-status').textContent = 'Not solved';
    // document.getElementById('part-one-status').className = 'part-status';
    
    // document.getElementById('part-two-status').textContent = 'Not solved';
    // document.getElementById('part-two-status').className = 'part-status';
    
    // Enable buttons
    document.getElementById('submit-one').disabled = false;
    document.getElementById('submit-two').disabled = false;
}

// Clear hint messages
function clearHints() {
    const hints = document.querySelectorAll('.hint');
    hints.forEach(hint => {
        hint.textContent = '';
        hint.className = 'hint';
    });
}

// Submit answer for part 1
async function submitAnswerOne() {
    if (!currentPuzzle) return;
    
    const answerInput = document.getElementById('answer-one');
    const answer = answerInput.value.trim();
    const hintElement = document.getElementById('hint-one');
    
    if (!answer) {
        hintElement.textContent = 'Please enter an answer';
        hintElement.className = 'hint incorrect';
        return;
    }
    
    // Disable button while checking
    const submitBtn = document.getElementById('submit-one');
    submitBtn.disabled = true;
    
    // Calculate SHA-256 hash of the answer
    const answerHash = await sha256(answer);
    
    // Check if hash matches
    if (answerHash === currentPuzzle.hash1) {
        // Correct answer
        hintElement.innerHTML = `
            <strong>Correct!</strong> You have earned one <span style="color: #cccccc;">silver *</span>!
        `;
        hintElement.className = 'hint correct';
        
        // Update status
        // document.getElementById('part-one-status').textContent = 'Solved';
        // document.getElementById('part-one-status').classList.add('solved');
        
        // Show part 2
        document.getElementById('part-two').classList.remove('hidden');
        
    } else {
        // Incorrect answer
        hintElement.textContent = "That's not the correct answer.";
        hintElement.className = 'hint incorrect';
        
        // Re-enable button
        submitBtn.disabled = false;
    }
}

// Submit answer for part 2
async function submitAnswerTwo() {
    if (!currentPuzzle) return;
    
    const answerInput = document.getElementById('answer-two');
    const answer = answerInput.value.trim();
    const hintElement = document.getElementById('hint-two');
    
    if (!answer) {
        hintElement.textContent = 'Please enter an answer';
        hintElement.className = 'hint incorrect';
        return;
    }
    
    // Disable button while checking
    const submitBtn = document.getElementById('submit-two');
    submitBtn.disabled = true;
    
    // Calculate SHA-256 hash of the answer
    const answerHash = await sha256(answer);
    
    // Check if hash matches
    if (answerHash === currentPuzzle.hash2) {
        // Correct answer
        // hintElement.textContent = '✓ Correct! Puzzle complete!';
        hintElement.innerHTML = `
            <strong>Correct!</strong> You have earned one <span style="color: #cccccc;">silver *</span> and one <span style="color: #ffd700;">gold *</span>!
        `;
        hintElement.className = 'hint correct';
        
        // Update status
        // document.getElementById('part-two-status').textContent = 'Solved';
        // document.getElementById('part-two-status').classList.add('solved');
        
        // Show success message
        document.getElementById('success-message').classList.remove('hidden');
    } else {
        // Incorrect answer
        hintElement.textContent = "That's not the correct answer.";
        hintElement.className = 'hint incorrect';
        
        // Re-enable button
        submitBtn.disabled = false;
    }
}

// SHA-256 hashing function
async function sha256(message) {
    // Encode message as UTF-8
    const msgBuffer = new TextEncoder().encode(message);
    
    // Hash the message
    const hashBuffer = await crypto.subtle.digest('SHA-256', msgBuffer);
    
    // Convert ArrayBuffer to hex string
    const hashArray = Array.from(new Uint8Array(hashBuffer));
    const hashHex = hashArray.map(b => b.toString(16).padStart(2, '0')).join('');
    
    return hashHex;
}

// Log to console on load
console.log('Puzzle page loaded. Ready for challenges!');
console.log(`Total puzzles available: ${PUZZLES.length}`);