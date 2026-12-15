def bubble_sort(items):
    """Sort a list in ascending order using bubble sort."""
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if items[index] > items[index + 1]:
                items[index], items[index + 1] = items[index + 1], items[index]
                swapped = True
        if not swapped:
            break
    return items


```python
def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers in the list."""
    # Simplified implementation
    return sum(number * number for number in numbers)
```