class Patient:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

class Obsessive_Compulsive_Scale:
    def __init__(self, patient, questions, answers):
        self.patient = patient
        self.questions = questions
        self.answers = answers
        
    def OCS(self):
        # calculates the score based on the patient's answers and returns a diagnosis message.
        score = self.answers
        messages = []
        if score <= 7:
            messages.append("'Very mild obsessive-compulsive symptoms' ,In most cases, you do not need treatment unless the rate is small because You avoid many situations, or you only have compulsions or obsessive actions.")
        elif score >= 8 and score <= 15:
            messages.append("'Mild symptoms' ,that are likely to interfere with your life in noticeable ways(If you have obsessive disorder Or thoughts, this means moderate intensity).")
        elif score >= 16 and score<= 23:
            messages.append("'Moderate symptoms' ,A score of 16 points is the minimum required to enter studies to treat obsessive-compulsive disorder.")
        elif score >= 24 and score<= 31 :
            messages.append("'Noticeable symptoms' , that are likely to greatly spoil your quality of life.")
        elif score>= 32 and score<= 40:
            messages.append("'Severe symptoms' ,that are likely to cause serious disability. You may need treatment by a specialist In obsessive-compulsive disorder.")
        return ' '.join(messages)

def get_patient_info():
    print("Please provide the following details:")
    name = input("Name: ").strip()
    age = int(input("Age: "))
    gender = input("Gender: ").strip().lower()
    patient = Patient(name, age, gender)
    return patient
    
def ask_question(question, answers):
    print(question)
    for i, answer in enumerate(answers):
        print(f"{i+1}. {answer}")
    user_input = input("Your answer: ")
    return int(user_input) - 1

def calculate_score(answers, user_answers):
    total_score = 0
    for i, user_answer in enumerate(user_answers):
        total_score += answers[i][1][user_answer]
    return total_score
# answers[i] retrieves the tuple corresponding to the current question.
# [1] is used to access the second element of the tuple, which contains the scores associated with each answer.
# [user_answer] indexes into this list to get the score for the user's selected answer

if __name__ == "__main__":
    patient = get_patient_info()
    print("Please answer the following questions to determine your score in the OCS: ")
    questions = ["The amount of time obsessive thoughts take up: ",
                "The amount of conflict that obsessive thoughts cause with your social and work activities: ",
                "The amount of stress and anxiety associated with obsessive thoughts: ",
                "The amount of effort expended in resisting obsessive thoughts (regardless of your success in resisting): ",
                "How much control you have over obsessive thoughts: ",
                "The amount of time you spend doing compulsions: ",
                "The amount of conflict that compulsive actions cause in your social and work activities: ",
                "The amount of stress and anxiety resulting from refraining from performing compulsive actions: ",
                "The amount of effort expended in resisting compulsions (regardless of how successful you are in resisting): ",
                "How much control you have over compulsions: "]
    answers = [
            (['Nothing','Less than an hour a day, or repeated occasionally (an average of 8 times or less a day)','From 1 to 3 hours a day, or repeated frequently (more than 8 times a day, but most hours of the day are free of obsessive thoughts)','From 3 to 8 hours a day, or occurs very frequently (happens more than 8 times a day and most hours of the day)','More than 8 hours a day, or it occurs constantly (more than you can tolerate, and rarely an hour goes by without many obsessions)],[0,1,2])'],
            [0,1,2,3,4]),
            (['There is None','Mild interference with social or work activities, but general activity is not affected.','Obvious but manageable conflict in social or work activities.','It causes a significant impairment in the performance of social or practical activities.','Caused a serious injury.'],
            [0,1,2,3,4]),
            (['There is None','Mild (sometimes), not annoying.','Moderate (often) and annoying but manageable.','Severe (most of the time) and very annoying.','Severe (permanent) stress, almost to the point of disability.'],
            [0,1,2,3,4]),
            (["I don't always make an effort to resist (or the ideas are so few that there is no need to resist).","I try to resist most of the time.","I make some effort to resist.","I surrender to all obsessive thoughts without trying to control them, and if I try to control them, it will be after hesitation.","I surrender completely and voluntarily to all obsessive thoughts"],
            [0,1,2,3,4]),
            (['Full control.','Great control, usually I can stop or distract myself from the obsession with some effort and focus.','Moderate control. Sometimes I can stop or distract myself from the obsession.','Little control. I rarely succeed in stopping the obsessions. I can only distract myself with difficulty.','No control. I can rarely distract myself from the obsessions, even for a few moments.'],
            [0,1,2,3,4]),
            (['Nothing','Less than an hour a day, or does things occasionally (no more than 8 times a day)','One to three hours a day, or you do things a lot (more than 8 times a day, but most hours Free from compulsions)','More than three hours a day, or doing things very frequently (more than 8 times a day and during most hours of the day)','More than 8 hours a day or doing things constantly (more than you can count, and rarely an hour goes by where you do not do the actions'],
            [0,1,2,3,4]),
            (['There is None','Mild interference with social or work activities, but general activity is not affected','Obvious but manageable conflict with social or work activities','It causes a significant impairment in the performance of social or practical activities','Causes significant disability'],
            [0,1,2,3,4]),
            (['There is None','Slight anxiety when refraining from doing things.','Anxiety appears but can be tolerated.','Obvious and very disturbing anxiety.','Severe anxiety that causes severe disability.'],
            [0,1,2,3,4]),
            (['I make an effort to always resist (or the compulsions are so few that there is no need to resist)','I try to resist most of the time','I make some attempts to resist.','Surrender to all compulsive actions without trying to control them, and if you try to control them, it will be after hesitation.','I surrender completely and voluntarily to all compulsive acts'],
            [0,1,2,3,4]),
            (['Total control.','I usually have difficulty stopping compulsions','Sometimes I can hardly stop compulsions.','I can hardly delay - just - compulsive actions, but I must do them until the end.','I can rarely delay compulsive actions, even for a moment.'],
            [0,1,2,3,4]),
        ]


    user_answers = []
    for i, question in enumerate(questions):
        user_answer = ask_question(question, answers[i][0])
        user_answers.append(user_answer)
#This block of code initializes an empty list user_answers to store the user's responses to the questionnaire.
# It iterates over each question in the questions list using the enumerate function. enumerate provides both the index i and the value question.
# For each question, it calls the ask_question function, passing the question and the list of possible answers (answers[i][0]). It stores the user's selected answer in the user_answer variable.
# The user_answer is then appended to the user_answers list. 
    try:
        total_score = calculate_score(answers, user_answers)
        print(f"Patient score is: {total_score}")
        scaler = Obsessive_Compulsive_Scale(patient, questions, total_score)
        diagnosis = scaler.OCS()
        print(diagnosis)
#It calculates the total score by calling the calculate_score function, passing the answers and user_answers.
# Prints out the total score of the patient.
# Creates an instance of the Obsessive_Compulsive_Scale class (scaler) with the patient's information, questions, and the total score.
# Calls the OCS method of the scaler instance to generate a diagnosis message based on the calculated score.
# Prints the diagnosis message. 
    except IndexError as e:
        print("Error:", e)
        print("There was an issue with calculating the score. Please ensure you have provided answers for all questions.")



