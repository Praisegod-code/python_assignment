# student score analyzer
#CLASS SN : B21

def get_score(prompt):
    #Ask for a valid score between 0 and 100. Keeps asking until valid.
    while True:
        try:
            score = float(input(prompt))
            if 0 <=  score <= 100:
                return score
            else:
                print("Score must be between 0 and 100. Try again.")
        except ValueError:
            print("Please enter a valid number.")
def main():
    print("=== Student Score Analyzer ===")
    while True:
        # Collect three validated scores
        score1 = get_score("Enter score 1 (0-100): ")
        score2 = get_score("Enter score 2 (0-100): ")
        score3 = get_score("Enter score 3 (0-100): ")

        # Calculate average
        average = (score1 + score2 + score3) / 3

        # Determine pass or fail
        result = "PASS" if average >= 50 else "FAIL"

        # Print formatted summary
        print("\n--- Summary ---")
        print(f"Score 1:  {score1}")
        print(f"Score 2:  {score2}")
        print(f"Score 3:  {score3}")
        print(f"Average:  {average:.2f}")
        print(f"Result:   {result}")

        # Ask to continue
        again = input("\nAnother student? (yes/no): ").strip().lower()
        if again != "yes":
            print("Goodbye!")
            break


if __name__ == "__main__":
     main()