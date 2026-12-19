#Input from user
textnumbers = input ('Enter numbers separated by spaces:')

#Convert text to numbers and split them
def convert_to_numbers (textnumbers):
    numbers = []
    pieces = textnumbers.split()
    for math in pieces:
        try:
            numbers.append(int(math))
        except ValueError:
            print ('Please insert numbers only, no text')
            exit ()
    return numbers

numbers = convert_to_numbers(textnumbers)

# Calculate mean from numbers
def calculate_mean (numbers):
    mean = sum(numbers) / len(numbers)
    return mean

mean = calculate_mean (numbers)

#Calculate median from numbers
def calculate_median (numbers):
    median_sorted = sorted(numbers)
    count = len(median_sorted)
    middle = count // 2
    if count % 2:
        return median_sorted[middle]
    else:
        return (median_sorted[middle - 1] + median_sorted[middle]) / 2

median = calculate_median(numbers)

#Calculate standard deviation from numbers
def calculate_std (numbers):
    mean = calculate_mean(numbers)
    squared_diffs = []
    for number in numbers:
        squared_diffs.append ((number - mean) ** 2)
    variance = sum(squared_diffs) / len (squared_diffs)
    return variance ** 0.5

sdeviation = calculate_std(numbers)



print ('Mean: ', round(mean, 2))
print ('Median: ' , round(median, 2))
print ('Standard deviation: ', round(sdeviation, 3))

