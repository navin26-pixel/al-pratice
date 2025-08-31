import random
import time
import sys

class NeuralNexusQuiz:
    def __init__(self):
        self.score = 0
        self.question_count = 0
        self.difficulty = 1  # 1-3 scale
        self.streak = 0
        self.player_name = ""
        self.questions_answered = []
        
        # AI/ML question database
        self.questions = [
            # Basic concepts
            {
                "question": "What does AI stand for?",
                "options": ["Artificial Intelligence", "Automated Inference", 
                           "Algorithmic Integration", "Adaptive Interface"],
                "answer": "Artificial Intelligence",
                "type": "multiple_choice",
                "difficulty": 1,
                "category": "Fundamentals"
            },
            {
                "question": "Which of these is NOT a type of machine learning?",
                "options": ["Supervised Learning", "Unsupervised Learning", 
                           "Reinforcement Learning", "Synthetic Learning"],
                "answer": "Synthetic Learning",
                "type": "multiple_choice",
                "difficulty": 1,
                "category": "ML Types"
            },
            {
                "question": "True or False: Neural networks are inspired by the human brain.",
                "options": ["True", "False"],
                "answer": "True",
                "type": "true_false",
                "difficulty": 1,
                "category": "Neural Networks"
            },
            
            # Intermediate concepts
            {
                "question": "Which algorithm is commonly used for classification problems?",
                "options": ["Linear Regression", "K-Means", "Support Vector Machines", "Apriori"],
                "answer": "Support Vector Machines",
                "type": "multiple_choice",
                "difficulty": 2,
                "category": "Algorithms"
            },
            {
                "question": "What is the purpose of a loss function in machine learning?",
                "options": ["To measure model performance", "To initialize parameters", 
                           "To visualize data", "To deploy models"],
                "answer": "To measure model performance",
                "type": "multiple_choice",
                "difficulty": 2,
                "category": "Training Concepts"
            },
            {
                "question": "Match the following terms with their definitions:",
                "pairs": {
                    "Overfitting": "Model performs well on training data but poorly on new data",
                    "Underfitting": "Model fails to capture patterns in the data",
                    "Regularization": "Technique to prevent overfitting"
                },
                "type": "matching",
                "difficulty": 2,
                "category": "Model Evaluation"
            },
            
            # Advanced concepts
            {
                "question": "Which of these is a type of recurrent neural network?",
                "options": ["CNN", "LSTM", "GAN", "Transformer"],
                "answer": "LSTM",
                "type": "multiple_choice",
                "difficulty": 3,
                "category": "Deep Learning"
            },
            {
                "question": "What does the 'attention mechanism' in transformers help with?",
                "options": ["Focusing on relevant parts of input", "Speeding up training", 
                           "Reducing memory usage", "Visualizing embeddings"],
                "answer": "Focusing on relevant parts of input",
                "type": "multiple_choice",
                "difficulty": 3,
                "category": "NLP"
            },
            {
                "question": "Arrange these AI milestones in chronological order:",
                "items": ["Deep Blue defeats Kasparov", "AlphaGo defeats Lee Sedol", 
                         "GPT-3 is released", "AlexNet wins ImageNet"],
                "correct_order": ["Deep Blue defeats Kasparov", "AlexNet wins ImageNet", 
                                 "AlphaGo defeats Lee Sedol", "GPT-3 is released"],
                "type": "ordering",
                "difficulty": 3,
                "category": "AI History"
            }
        ]
        
        # Power-ups available in the game
        self.power_ups = {
            "fifty_fifty": {"name": "50/50", "uses": 2, "description": "Eliminate two wrong answers"},
            "hint": {"name": "Hint", "uses": 3, "description": "Get a helpful hint"},
            "time_boost": {"name": "Time Boost", "uses": 1, "description": "Get extra time for difficult questions"},
            "double_points": {"name": "Double Points", "uses": 1, "description": "Next correct answer worth 2x points"}
        }

    def animate_text(self, text, delay=0.03):
        """Display text with a typewriter effect"""
        for char in text:
            print(char, end='', flush=True)
            time.sleep(delay)
        print()

    def display_header(self):
        """Display the game header"""
        print("\n" + "="*60)
        print("            NEURAL NEXUS: AI/ML KNOWLEDGE CHALLENGE")
        print("="*60)

    def welcome_player(self):
        """Display welcome message and get player name"""
        self.display_header()
        self.animate_text("Welcome to the Neural Nexus Quiz!")
        self.animate_text("Test your knowledge of Artificial Intelligence and Machine Learning.")
        print("\n")
        self.player_name = input("Enter your name: ").strip()
        self.animate_text(f"\nHello, {self.player_name}! Let's begin your AI journey...")

    def select_difficulty(self):
        """Let player select difficulty level"""
        print("\nSelect difficulty level:")
        print("1. Novice (Easier questions)")
        print("2. Engineer (Medium difficulty)")
        print("3. Researcher (Challenging questions)")
        
        while True:
            choice = input("\nEnter choice (1-3): ").strip()
            if choice in ['1', '2', '3']:
                self.difficulty = int(choice)
                break
            else:
                print("Please enter a valid option (1, 2, or 3)")

    def ask_question(self, question):
        """Display a question and get user's answer"""
        self.display_header()
        print(f"Category: {question['category']} | Difficulty: {'★' * question['difficulty']}")
        print(f"\nQuestion #{self.question_count + 1}:")
        print(question['question'])
        
        # Handle different question types
        if question['type'] == 'multiple_choice' or question['type'] == 'true_false':
            for i, option in enumerate(question['options']):
                print(f"   {i+1}. {option}")
            
            while True:
                try:
                    choice = int(input("\nYour answer (enter number): "))
                    if 1 <= choice <= len(question['options']):
                        user_answer = question['options'][choice-1]
                        return user_answer
                    else:
                        print(f"Please enter a number between 1 and {len(question['options'])}")
                except ValueError:
                    print("Please enter a valid number")
                    
        elif question['type'] == 'matching':
            print("\nMatch the items on the left with their definitions:")
            items = list(question['pairs'].keys())
            definitions = list(question['pairs'].values())
            random.shuffle(definitions)
            
            for i, item in enumerate(items):
                print(f"   {item}")
                
            print("\nDefinitions:")
            for i, definition in enumerate(definitions):
                print(f"   {i+1}. {definition}")
                
            print("\nEnter your matches as comma-separated pairs (e.g., Overfitting:2, Underfitting:1)")
            user_input = input("Your answer: ")
            return user_input
            
        elif question['type'] == 'ordering':
            print("\nArrange these items in correct order:")
            items = question['items'].copy()
            random.shuffle(items)
            
            for i, item in enumerate(items):
                print(f"   {i+1}. {item}")
                
            print("\nEnter the correct order as comma-separated numbers (e.g., 3,1,4,2)")
            user_input = input("Your answer: ")
            return user_input

    def check_answer(self, question, user_answer):
        """Check if the user's answer is correct and update score"""
        correct = False
        feedback = ""
        
        if question['type'] in ['multiple_choice', 'true_false']:
            correct = (user_answer == question['answer'])
            if correct:
                feedback = "✓ Correct! " + self.get_ai_fact(question['category'])
            else:
                feedback = f"✗ Incorrect. The correct answer is: {question['answer']}"
                
        elif question['type'] == 'matching':
            # Parse user input and check matches
            try:
                pairs = user_answer.split(',')
                user_matches = {}
                for pair in pairs:
                    key, value = pair.split(':')
                    user_matches[key.strip()] = int(value.strip())
                
                correct = True
                for key, value in user_matches.items():
                    correct_def_index = list(question['pairs'].values()).index(question['pairs'][key]) + 1
                    if value != correct_def_index:
                        correct = False
                        break
                
                if correct:
                    feedback = "✓ All matches correct! " + self.get_ai_fact(question['category'])
                else:
                    feedback = "✗ Some matches incorrect. The correct matches are:\n"
                    for key, value in question['pairs'].items():
                        def_index = list(question['pairs'].values()).index(value) + 1
                        feedback += f"   {key}: {def_index}\n"
            except:
                correct = False
                feedback = "Invalid format. Please use the format: Item1:Number, Item2:Number"
                
        elif question['type'] == 'ordering':
            try:
                user_order = [int(x.strip()) for x in user_answer.split(',')]
                if len(user_order) != len(question['correct_order']):
                    correct = False
                    feedback = "Incorrect number of items. Please provide all numbers."
                else:
                    user_sequence = [question['items'][i-1] for i in user_order]
                    correct = (user_sequence == question['correct_order'])
                    
                    if correct:
                        feedback = "✓ Correct order! " + self.get_ai_fact(question['category'])
                    else:
                        feedback = "✗ Incorrect order. The correct order is:\n"
                        for i, item in enumerate(question['correct_order']):
                            feedback += f"   {i+1}. {item}\n"
            except:
                correct = False
                feedback = "Invalid format. Please use the format: 1,2,3,4"
        
        # Update score and streak
        if correct:
            points = question['difficulty'] * 10
            self.score += points
            self.streak += 1
            
            # Bonus for streaks
            if self.streak >= 3:
                bonus = self.streak * 5
                self.score += bonus
                feedback += f"\n🔥 Streak bonus: +{bonus} points ({self.streak} in a row!)"
        else:
            self.streak = 0
            
        self.question_count += 1
        self.questions_answered.append((question, correct))
        
        return correct, feedback

    def get_ai_fact(self, category):
        """Return an interesting fact related to the question category"""
        facts = {
            "Fundamentals": "Did you know? The term 'Artificial Intelligence' was first coined at Dartmouth College in 1956.",
            "ML Types": "Machine learning models can be categorized based on their learning style: supervised, unsupervised, or reinforcement learning.",
            "Neural Networks": "The first artificial neuron was proposed by Warren McCulloch and Walter Pitts in 1943.",
            "Algorithms": "The Support Vector Machine algorithm was developed at AT&T Bell Laboratories in the 1990s.",
            "Training Concepts": "Regularization techniques like L1 and L2 help prevent overfitting by adding penalty terms to the loss function.",
            "Model Evaluation": "Cross-validation is a statistical method used to evaluate machine learning models on limited data samples.",
            "Deep Learning": "Deep learning models have millions or even billions of parameters that are optimized during training.",
            "NLP": "Transformer architectures, introduced in 2017, revolutionized natural language processing tasks.",
            "AI History": "The concept of AI dates back to ancient history, with myths of artificial beings endowed with intelligence."
        }
        
        return facts.get(category, "Interesting fact: AI systems can now generate realistic images and text!")

    def show_progress(self):
        """Display the player's current progress"""
        correct_count = sum(1 for _, correct in self.questions_answered if correct)
        accuracy = (correct_count / self.question_count * 100) if self.question_count > 0 else 0
        
        print(f"\n{'='*40}")
        print(f"PROGRESS: {self.question_count} questions answered")
        print(f"SCORE: {self.score} points")
        print(f"ACCURACY: {accuracy:.1f}%")
        print(f"CURRENT STREAK: {self.streak}")
        print(f"{'='*40}")

    def offer_hint(self, question):
        """Provide a hint for the current question"""
        if question['type'] in ['multiple_choice', 'true_false']:
            # For multiple choice, eliminate one wrong option
            wrong_options = [opt for opt in question['options'] if opt != question['answer']]
            if wrong_options:
                eliminated = random.choice(wrong_options)
                print(f"\n💡 Hint: '{eliminated}' is not the correct answer.")
                
        elif question['type'] == 'matching':
            # Reveal one correct match
            key = random.choice(list(question['pairs'].keys()))
            value = question['pairs'][key]
            def_index = list(question['pairs'].values()).index(value) + 1
            print(f"\n💡 Hint: '{key}' matches with definition #{def_index}")
            
        elif question['type'] == 'ordering':
            # Reveal the position of one item
            item = random.choice(question['correct_order'])
            position = question['correct_order'].index(item) + 1
            print(f"\n💡 Hint: '{item}' should be in position #{position}")

    def run_quiz(self):
        """Main method to run the quiz game"""
        self.welcome_player()
        self.select_difficulty()
        
        # Filter questions by selected difficulty
        available_questions = [q for q in self.questions if q['difficulty'] <= self.difficulty]
        random.shuffle(available_questions)
        
        # Main game loop
        for question in available_questions:
            user_answer = self.ask_question(question)
            
            # Check for special commands
            if user_answer.lower() == 'quit':
                break
            elif user_answer.lower() == 'hint':
                self.offer_hint(question)
                user_answer = self.ask_question(question)
            elif user_answer.lower() == 'powerup':
                self.use_power_up(question)
                user_answer = self.ask_question(question)
                
            correct, feedback = self.check_answer(question, user_answer)
            print(f"\n{feedback}")
            
            self.show_progress()
            
            # Ask if player wants to continue after every 3 questions
            if self.question_count % 3 == 0 and self.question_count > 0:
                continue_playing = input("\nContinue to next question? (y/n): ").lower()
                if continue_playing != 'y':
                    break
        
        # End of quiz
        self.display_results()

    def display_results(self):
        """Display final results and performance analysis"""
        self.display_header()
        print("🎉 QUIZ COMPLETE! 🎉")
        print(f"\nPlayer: {self.player_name}")
        print(f"Final Score: {self.score} points")
        print(f"Questions Answered: {self.question_count}")
        
        correct_count = sum(1 for _, correct in self.questions_answered if correct)
        accuracy = (correct_count / self.question_count * 100) if self.question_count > 0 else 0
        print(f"Accuracy: {accuracy:.1f}%")
        
        # Category performance
        categories = {}
        for question, correct in self.questions_answered:
            cat = question['category']
            if cat not in categories:
                categories[cat] = {'total': 0, 'correct': 0}
            categories[cat]['total'] += 1
            if correct:
                categories[cat]['correct'] += 1
        
        print("\nCategory Performance:")
        for cat, stats in categories.items():
            cat_accuracy = (stats['correct'] / stats['total'] * 100) if stats['total'] > 0 else 0
            print(f"  {cat}: {stats['correct']}/{stats['total']} ({cat_accuracy:.1f}%)")
        
        # Performance feedback
        if accuracy >= 80:
            print("\n🌟 Outstanding! You're an AI expert!")
        elif accuracy >= 60:
            print("\n👍 Great job! You have solid AI knowledge!")
        elif accuracy >= 40:
            print("\n📚 Good effort! Keep learning about AI!")
        else:
            print("\n💡 A good start! AI is a complex field worth exploring!")
        
        print("\nThanks for playing Neural Nexus Quiz!")
        print("Keep learning and exploring the fascinating world of AI!")

    def use_power_up(self, question):
        """Allow player to use a power-up"""
        print("\nAvailable Power-ups:")
        for i, (key, value) in enumerate(self.power_ups.items()):
            if value['uses'] > 0:
                print(f"{i+1}. {value['name']} ({value['uses']} left) - {value['description']}")
        
        choice = input("Select a power-up (or 'cancel' to go back): ").strip()
        if choice.lower() == 'cancel':
            return
        
        try:
            choice_idx = int(choice) - 1
            power_up_key = list(self.power_ups.keys())[choice_idx]
            power_up = self.power_ups[power_up_key]
            
            if power_up['uses'] > 0:
                power_up['uses'] -= 1
                print(f"\nUsing {power_up['name']} power-up!")
                
                if power_up_key == 'fifty_fifty':
                    self.use_fifty_fifty(question)
                elif power_up_key == 'hint':
                    self.offer_hint(question)
                elif power_up_key == 'time_boost':
                    print("⏱️  Time extended for this question!")
                elif power_up_key == 'double_points':
                    print("2X Points activated for next correct answer!")
            else:
                print("This power-up has no uses left.")
        except (ValueError, IndexError):
            print("Invalid power-up selection.")

    def use_fifty_fifty(self, question):
        """Eliminate two wrong options for multiple choice questions"""
        if question['type'] in ['multiple_choice', 'true_false']:
            wrong_options = [opt for opt in question['options'] if opt != question['answer']]
            if len(wrong_options) >= 2:
                eliminated = random.sample(wrong_options, 2)
                print(f"❌ Eliminated: '{eliminated[0]}' and '{eliminated[1]}'")
            else:
                print("Not enough options to eliminate for this question type.")

def main():
    """Main function to run the game"""
    quiz = NeuralNexusQuiz()
    quiz.run_quiz()
    
    # Ask if player wants to play again
    while True:
        play_again = input("\nWould you like to play again? (y/n): ").lower()
        if play_again == 'y':
            quiz = NeuralNexusQuiz()
            quiz.run_quiz()
        else:
            print("Thanks for playing! Goodbye!")
            break

if __name__ == "__main__":
    main()