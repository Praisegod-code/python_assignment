def validate_scores(*scores):
    '''validate scores and seperate valid from invalid entries'''
    valid_scores = []
    invalid_scores = []
#check for scores
    for entry in scores:
        try:
            score = float(entry)
            if 0 <= score <= 100:
                valid_scores.append(score)
            else:
                invalid_scores.append(entry)
        except Exception as e:
            invalid_scores.append(entry)
    
    return (valid_scores, invalid_scores)
    
def get_grade(average):
    '''return a grade based on average  score'''
# determine grade
    if 70 <= average <= 100:
        return 'A'

    if 60 <= average <= 69:
        return 'B'

    elif 50 <= average <= 59:
        return 'C'

    elif 40 <= average <= 49:
        return 'D'

    else:
        return 'F'
    
if __name__ == "__main__": 
    # sample data
    raw = (85, "pass", 72, 101, 63, None, 55)
    valid, invalid = validate_scores(*raw)
    
avg = sum(valid)/ len(valid)
grade = get_grade(avg)


print("Valid:", valid)
print("Invalid:", invalid)
print(f'Average: {avg:.2f} Grade: {grade}')

