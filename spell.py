from spellchecker import SpellChecker

# step-2 creating the app class
class SpellCheckerApp:
    def __init__(self):  # Fixed: added double underscores
        self.spell = SpellChecker()

    def correct_text(self, text):
        words = text.split() 
        corrected_words = []

        for word in words:
            # Get the best suggestion
            corrected_word = self.spell.correction(word)
            
            # If no suggestion is found, keep the original word
            if corrected_word is None:
                corrected_word = word
            
            if corrected_word.lower() != word.lower():
                print(f'Correcting "{word}" to "{corrected_word}"')
            
            corrected_words.append(corrected_word)

        # step-3 returning the corrected text
        return ' '.join(corrected_words)

    # step-4 running the app
    def run(self):
        print("\n--- Spell Checker ---")

        while True:
            text = input('\nEnter text to check (or type "exit" to quit): ')

            if text.lower() == 'exit':
                print('Closing the program....')
                break

            corrected_text = self.correct_text(text)
            print(f'Corrected Text : {corrected_text}')

# step-5 running the main program
if __name__ == "__main__":  # Fixed: added double underscores
    app = SpellCheckerApp()
    app.run()