"""
Homework Week 5 - Cafiero
Tristin Houston
thousto2@uvm.edu

"""



def mean(values):
    return sum(values) / len(values) if len(values) > 0 else 0


calories = []

if __name__ == '__main__':

    print("Welcome to your calorie tracker app!")
    print("Follow the prompts to track your calories throughout the day!")

#Use loops to collect data for certain amounts of certain things
for i, meal in enumerate(["breakfast", "mid-morning snack", "lunch", "dinner", "evening snack"], start=0):
    while True:
        try:
            calorie_count = int(input(f"Enter the calorie count for {meal}: "))
            if calorie_count >= 0:
                break
            else:
                print("Please enter a non-negative integer for the calorie count.")
        except ValueError:
            print("Please enter a valid integer for the calorie count.")
            
            
    calories.append(calorie_count)

    total_calories = sum(calories)
    print(f"You have now consumed {total_calories:,} clories from {i} meal(s)")
    
average_calories = mean(calories)
print(f"Total calories consumed: {total_calories:,}")
print(f"Average calories per meal or snack: {average_calories:.1f}")
