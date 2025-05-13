import { useState } from 'react';
import { Clock, Award, Users, Brain, BookOpen, ChevronRight, X, ArrowLeft, Zap, Star } from 'lucide-react';

export default function GamesList() {
  const [games, setGames] = useState([
    {
      id: 1,
      name: "Daily Puzzle",
      icon: <Clock className="text-blue-600" />,
      iconBg: "bg-blue-100",
      stats: "New challenge available",
      connections: 12,
      description: "Solve the daily crossword-style puzzle with professional terms",
    },
    {
      id: 2,
      name: "Word Connect",
      icon: <BookOpen className="text-green-600" />,
      iconBg: "bg-green-100",
      stats: "5 connections made today",
      connections: 8,
      description: "Connect related industry terms to build your vocabulary",
    },
    {
      id: 3,
      name: "Brain Teaser",
      icon: <Brain className="text-purple-600" />,
      iconBg: "bg-purple-100",
      stats: "Medium difficulty",
      connections: 4,
      description: "Solve logical puzzles that enhance critical thinking skills",
    },
    {
      id: 4,
      name: "Trivia Champion",
      icon: <Award className="text-yellow-600" />,
      iconBg: "bg-yellow-100",
      stats: "Complete your daily streak",
      connections: 15,
      description: "Test your knowledge across various professional domains",
    },
    {
      id: 5,
      name: "Network Builder",
      icon: <Users className="text-red-600" />,
      iconBg: "bg-red-100",
      stats: "Connect with professionals",
      connections: 23,
      description: "Match professionals by their skills and industries",
    },
  ]);

  const [activeGame, setActiveGame] = useState(null);
  const [gameState, setGameState] = useState({});

  // Game specific states
  const [dailyPuzzleState, setDailyPuzzleState] = useState({
    grid: [
      ["M", "A", "R", "K", "E", "T"],
      ["", "N", "", "", "", "E"],
      ["", "A", "", "", "", "A"],
      ["", "L", "E", "A", "D", "M"],
      ["", "Y", "", "", "", ""],
      ["S", "T", "R", "A", "T", ""],
    ],
    clues: {
      across: [
        "1. Business environment with buyers and sellers",
        "4. Person who guides a team or project",
        "5. Plan of action to achieve goals"
      ],
      down: [
        "1. Analysis of data to gain insights",
        "2. Building relationships for business purposes",
        "3. Group collaboration to solve problems" 
      ],
    },
    currentClue: "",
    score: 0
  });

  const [wordConnectState, setWordConnectState] = useState({
    words: ["MARKETING", "FINANCE", "STRATEGY", "LEADERSHIP", "DATA", "NETWORK"],
    selected: [],
    found: [],
    score: 0
  });

  const [brainTeaserState, setBrainTeaserState] = useState({
    question: "If a company has 7 departments and each department needs to meet with every other department once, how many meetings need to be scheduled?",
    options: ["21 meetings", "14 meetings", "42 meetings", "7 meetings"],
    answer: "21 meetings",
    selected: null,
    score: 0
  });

  const [triviaState, setTriviaState] = useState({
    question: "Which company pioneered the 'Just In Time' manufacturing system?",
    options: ["Ford", "Toyota", "General Electric", "Honda"],
    answer: "Toyota",
    selected: null,
    streak: 0,
    score: 0
  });

  const [networkBuilderState, setNetworkBuilderState] = useState({
    professionals: [
      { id: 1, name: "Alex", role: "Software Engineer", skills: ["JavaScript", "React"], matched: false },
      { id: 2, name: "Jamie", role: "UX Designer", skills: ["UI Design", "User Research"], matched: false },
      { id: 3, name: "Taylor", role: "Project Manager", skills: ["Agile", "Leadership"], matched: false },
      { id: 4, name: "Morgan", role: "Data Analyst", skills: ["SQL", "Python"], matched: false },
      { id: 5, name: "Casey", role: "Marketing Specialist", skills: ["SEO", "Content Strategy"], matched: false }
    ],
    selected: null,
    matchedPairs: [],
    score: 0
  });

  // Game handlers
  const handleWordSelect = (word) => {
    if (wordConnectState.found.includes(word)) return;
    
    const newSelected = [...wordConnectState.selected];
    if (newSelected.includes(word)) {
      // Remove if already selected
      const index = newSelected.indexOf(word);
      newSelected.splice(index, 1);
    } else {
      // Add to selection
      newSelected.push(word);
      
      // Check if we have a valid pair
      if (newSelected.length === 2) {
        const validPairs = {
          "MARKETING": ["STRATEGY", "DATA"],
          "FINANCE": ["DATA", "STRATEGY"],
          "STRATEGY": ["MARKETING", "LEADERSHIP", "FINANCE"],
          "LEADERSHIP": ["STRATEGY", "NETWORK"],
          "DATA": ["MARKETING", "FINANCE"],
          "NETWORK": ["LEADERSHIP"]
        };
        
        if (validPairs[newSelected[0]]?.includes(newSelected[1]) || 
            validPairs[newSelected[1]]?.includes(newSelected[0])) {
          // Valid match
          setWordConnectState(prev => ({
            ...prev,
            found: [...prev.found, ...newSelected],
            selected: [],
            score: prev.score + 10
          }));
        } else {
          // Invalid match, clear selection
          setTimeout(() => {
            setWordConnectState(prev => ({
              ...prev,
              selected: []
            }));
          }, 1000);
        }
      }
    }
    
    setWordConnectState(prev => ({
      ...prev,
      selected: newSelected
    }));
  };

  const handleTriviaAnswer = (option) => {
    const correct = option === triviaState.answer;
    setTriviaState(prev => ({
      ...prev,
      selected: option,
      streak: correct ? prev.streak + 1 : 0,
      score: correct ? prev.score + 10 : prev.score
    }));
  };

  const handleBrainTeaserAnswer = (option) => {
    const correct = option === brainTeaserState.answer;
    setBrainTeaserState(prev => ({
      ...prev,
      selected: option,
      score: correct ? prev.score + 15 : prev.score
    }));
  };

  const handleProfessionalSelect = (professional) => {
    if (professional.matched) return;
    
    if (networkBuilderState.selected === null) {
      setNetworkBuilderState(prev => ({
        ...prev,
        selected: professional
      }));
    } else {
      // Check if they're a good match based on complementary skills
      const complementaryPairs = {
        "Software Engineer": ["UX Designer", "Project Manager"],
        "UX Designer": ["Software Engineer", "Marketing Specialist"],
        "Project Manager": ["Software Engineer", "Data Analyst"],
        "Data Analyst": ["Project Manager", "Marketing Specialist"],
        "Marketing Specialist": ["UX Designer", "Data Analyst"]
      };
      
      const isMatch = complementaryPairs[networkBuilderState.selected.role]?.includes(professional.role);
      
      if (isMatch) {
        // Create a match
        const updatedProfessionals = networkBuilderState.professionals.map(p => {
          if (p.id === professional.id || p.id === networkBuilderState.selected.id) {
            return { ...p, matched: true };
          }
          return p;
        });
        
        setNetworkBuilderState(prev => ({
          ...prev,
          professionals: updatedProfessionals,
          selected: null,
          matchedPairs: [...prev.matchedPairs, [prev.selected, professional]],
          score: prev.score + 20
        }));
      } else {
        // No match, reset selection
        setTimeout(() => {
          setNetworkBuilderState(prev => ({
            ...prev,
            selected: null
          }));
        }, 1000);
      }
    }
  };

  const handleClueClick = (clue) => {
    setDailyPuzzleState(prev => ({
      ...prev,
      currentClue: clue
    }));
  };

  const openGame = (gameId) => {
    setActiveGame(gameId);
  };

  const closeGame = () => {
    setActiveGame(null);
  };

  // Render specific game
  const renderGame = () => {
    if (!activeGame) return null;

    const game = games.find(g => g.id === activeGame);
    
    switch (game.id) {
      case 1: // Daily Puzzle
        return (
          <div className="p-4">
            <h2 className="text-xl font-bold mb-4">Daily Crossword Puzzle</h2>
            <div className="mb-4">
              <div className="mb-2 font-medium">Current Clue: {dailyPuzzleState.currentClue}</div>
              <div className="grid grid-cols-6 gap-1">
                {dailyPuzzleState.grid.map((row, rowIdx) => (
                  row.map((cell, colIdx) => (
                    <div 
                      key={`${rowIdx}-${colIdx}`} 
                      className={`w-10 h-10 flex items-center justify-center border ${cell ? 'bg-white' : 'bg-gray-800'}`}
                    >
                      {cell}
                    </div>
                  ))
                ))}
              </div>
            </div>
            <div className="grid grid-cols-2 gap-4">
              <div>
                <h3 className="font-medium mb-2">Across</h3>
                <ul className="space-y-1">
                  {dailyPuzzleState.clues.across.map((clue, idx) => (
                    <li 
                      key={`across-${idx}`} 
                      className="text-sm cursor-pointer hover:text-blue-600"
                      onClick={() => handleClueClick(clue)}
                    >
                      {clue}
                    </li>
                  ))}
                </ul>
              </div>
              <div>
                <h3 className="font-medium mb-2">Down</h3>
                <ul className="space-y-1">
                  {dailyPuzzleState.clues.down.map((clue, idx) => (
                    <li 
                      key={`down-${idx}`} 
                      className="text-sm cursor-pointer hover:text-blue-600"
                      onClick={() => handleClueClick(clue)}
                    >
                      {clue}
                    </li>
                  ))}
                </ul>
              </div>
            </div>
            <div className="mt-4 p-2 bg-blue-50 rounded">
              <p className="text-sm text-blue-600">Solve the crossword to earn points and improve your business vocabulary!</p>
            </div>
          </div>
        );
          
      case 2: // Word Connect
        return (
          <div className="p-4">
            <h2 className="text-xl font-bold mb-4">Word Connect</h2>
            <p className="mb-4 text-sm">Select two related business terms to make connections.</p>
            
            <div className="grid grid-cols-2 gap-4 mb-4">
              {wordConnectState.words.map(word => (
                <button 
                  key={word}
                  onClick={() => handleWordSelect(word)}
                  className={`p-3 rounded-lg text-center font-medium ${
                    wordConnectState.found.includes(word) ? 'bg-green-100 text-green-700' :
                    wordConnectState.selected.includes(word) ? 'bg-blue-100 text-blue-700' :
                    'bg-gray-100 hover:bg-gray-200'
                  }`}
                  disabled={wordConnectState.found.includes(word)}
                >
                  {word}
                </button>
              ))}
            </div>
            
            <div className="flex justify-between items-center p-2 bg-blue-50 rounded">
              <div className="text-sm text-blue-600">Score: {wordConnectState.score}</div>
              <div className="text-sm text-blue-600">
                {wordConnectState.found.length/2} of {wordConnectState.words.length/2} pairs found
              </div>
            </div>
          </div>
        );
          
      case 3: // Brain Teaser
        return (
          <div className="p-4">
            <h2 className="text-xl font-bold mb-4">Brain Teaser</h2>
            <div className="bg-purple-50 p-4 rounded-lg mb-4">
              <p className="text-purple-800">{brainTeaserState.question}</p>
            </div>
            
            <div className="space-y-2 mb-4">
              {brainTeaserState.options.map(option => (
                <button
                  key={option}
                  onClick={() => handleBrainTeaserAnswer(option)}
                  className={`w-full p-3 text-left rounded-lg ${
                    brainTeaserState.selected === option ? 
                      (option === brainTeaserState.answer ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700') :
                      'bg-gray-100 hover:bg-gray-200'
                  }`}
                  disabled={brainTeaserState.selected !== null}
                >
                  {option}
                </button>
              ))}
            </div>
            
            {brainTeaserState.selected && (
              <div className={`p-3 rounded-lg ${
                brainTeaserState.selected === brainTeaserState.answer ? 
                  'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
              }`}>
                {brainTeaserState.selected === brainTeaserState.answer ? 
                  'Correct! You earned 15 points.' : 
                  `Incorrect. The correct answer is ${brainTeaserState.answer}.`}
              </div>
            )}
            
            <div className="mt-4 flex justify-end">
              <div className="text-sm text-purple-600">Score: {brainTeaserState.score}</div>
            </div>
          </div>
        );
          
      case 4: // Trivia Champion
        return (
          <div className="p-4">
            <h2 className="text-xl font-bold mb-4">Trivia Champion</h2>
            
            <div className="flex items-center mb-4">
              <div className="flex">
                {[...Array(5)].map((_, i) => (
                  <Star 
                    key={i} 
                    size={20} 
                    className={i < triviaState.streak ? "text-yellow-500 fill-yellow-500" : "text-gray-300"} 
                  />
                ))}
              </div>
              <div className="ml-2 text-sm text-gray-600">
                Current streak: {triviaState.streak}
              </div>
            </div>
            
            <div className="bg-yellow-50 p-4 rounded-lg mb-4">
              <p className="text-yellow-800">{triviaState.question}</p>
            </div>
            
            <div className="space-y-2 mb-4">
              {triviaState.options.map(option => (
                <button
                  key={option}
                  onClick={() => handleTriviaAnswer(option)}
                  className={`w-full p-3 text-left rounded-lg ${
                    triviaState.selected === option ? 
                      (option === triviaState.answer ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-700') :
                      'bg-gray-100 hover:bg-gray-200'
                  }`}
                  disabled={triviaState.selected !== null}
                >
                  {option}
                </button>
              ))}
            </div>
            
            {triviaState.selected && (
              <div className={`p-3 rounded-lg ${
                triviaState.selected === triviaState.answer ? 
                  'bg-green-100 text-green-700' : 'bg-red-100 text-red-700'
              }`}>
                {triviaState.selected === triviaState.answer ? 
                  'Correct! Keep your streak going.' : 
                  `Incorrect. The correct answer is ${triviaState.answer}.`}
              </div>
            )}
            
            <div className="mt-4 flex justify-between">
              <div className="text-sm text-yellow-600">Complete your daily challenges to earn badges!</div>
              <div className="text-sm text-yellow-600">Score: {triviaState.score}</div>
            </div>
          </div>
        );
          
      case 5: // Network Builder
        return (
          <div className="p-4">
            <h2 className="text-xl font-bold mb-4">Network Builder</h2>
            <p className="mb-4 text-sm">Match professionals with complementary skills to build your network.</p>
            
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 mb-4">
              {networkBuilderState.professionals.map(professional => (
                <div
                  key={professional.id}
                  onClick={() => handleProfessionalSelect(professional)}
                  className={`p-3 rounded-lg cursor-pointer ${
                    professional.matched ? 'bg-green-100 text-green-700' :
                    professional.id === networkBuilderState.selected?.id ? 'bg-blue-100 text-blue-700 border-2 border-blue-300' :
                    'bg-gray-100 hover:bg-gray-200'
                  }`}
                >
                  <div className="font-medium">{professional.name}</div>
                  <div className="text-sm">{professional.role}</div>
                  <div className="flex flex-wrap gap-1 mt-1">
                    {professional.skills.map(skill => (
                      <span key={skill} className="px-2 py-1 text-xs bg-white rounded-full">{skill}</span>
                    ))}
                  </div>
                </div>
              ))}
            </div>
            
            <div className="mt-4 p-2 bg-blue-50 rounded flex justify-between">
              <div className="text-sm text-blue-600">
                {networkBuilderState.matchedPairs.length} of {Math.floor(networkBuilderState.professionals.length/2)} pairs matched
              </div>
              <div className="text-sm text-blue-600">Score: {networkBuilderState.score}</div>
            </div>
          </div>
        );
          
      default:
        return <div>Game content coming soon!</div>;
    }
  };

  return (
    <div className="max-w-md mx-auto bg-white rounded-lg shadow-lg overflow-hidden">
      {activeGame ? (
        <>
          {/* Game screen */}
          <div className="bg-blue-700 p-4 flex items-center">
            <button onClick={closeGame} className="mr-2 text-white">
              <ArrowLeft />
            </button>
            <div>
              <h1 className="text-white text-xl font-semibold">
                {games.find(g => g.id === activeGame)?.name}
              </h1>
              <p className="text-blue-100 text-sm">
                {games.find(g => g.id === activeGame)?.description}
              </p>
            </div>
          </div>
          
          {renderGame()}
        </>
      ) : (
        <>
          {/* Games list */}
          <div className="bg-blue-700 p-4">
            <h1 className="text-white text-xl font-semibold">Daily Games</h1>
            <p className="text-blue-100 text-sm">Build skills while networking</p>
          </div>

          <div className="divide-y divide-gray-200">
            {games.map((game) => (
              <div 
                key={game.id} 
                className="flex items-center p-4 hover:bg-gray-50 cursor-pointer"
                onClick={() => openGame(game.id)}
              >
                <div className={`p-3 rounded-lg mr-3 ${game.iconBg}`}>
                  {game.icon}
                </div>
                <div className="flex-grow">
                  <h3 className="font-medium text-gray-900">{game.name}</h3>
                  <p className="text-sm text-gray-500">{game.stats}</p>
                </div>
                <div className="flex flex-col items-end">
                  <div className="flex items-center text-sm text-gray-500 mb-1">
                    <Users size={14} className="mr-1" />
                    <span>{game.connections}</span>
                  </div>
                  <ChevronRight className="text-gray-400" size={20} />
                </div>
              </div>
            ))}
          </div>

          <div className="bg-gray-50 p-4 text-center">
            <button className="text-blue-600 font-medium text-sm">
              View all games in your network
            </button>
          </div>
        </>
      )}
    </div>
  );
}
