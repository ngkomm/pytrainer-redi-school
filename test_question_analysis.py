# from question_analysis import count_questions_by_topic, count_questions_by_level 

#from data_manager import load_questions

#questions = load_questions()
#print(count_questions_by_topic(questions))
#print(count_questions_by_level (questions))

#from question_analysis import count_questions_by_type
#from data_manager import load_questions

#questions = load_questions()
#print(count_questions_by_type(questions))

from question_analysis import get_total_questions 
from data_manager import load_questions 
questions = load_questions() 
print(get_total_questions(questions))

