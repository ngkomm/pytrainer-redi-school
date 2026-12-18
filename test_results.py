
from results import calculate_score, calculate_percentage, format_results 

results = ["Correct", "Incorrect", "Correct", "Correct"]

correct_count = calculate_score(results)
total_count = len(results)
percentage = calculate_percentage(correct_count, total_count)

print (correct_count) 

print(calculate_percentage(correct_count, total_count))

print(format_results(correct_count, total_count, percentage)) 
