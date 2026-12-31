
import math

print("=" * 55)
print("       SHOPSPHERE - SCALABILITY AUDIT")
print("       CSA06 - DESIGN AND ANALYSIS OF ALGORITHMS")
print("=" * 55)


# -------------------------------------------------
# M1 - DUPLICATE LISTING DETECTOR
# -------------------------------------------------

print("\nM1 - DUPLICATE LISTING DETECTOR")

products = [
    ("Laptop", "Seller1"),
    ("Mobile", "Seller2"),
    ("Laptop", "Seller1"),
    ("Tablet", "Seller3"),
    ("Mobile", "Seller2")
]

comparisons = 0

for i in range(len(products) - 1):
    for j in range(i + 1, len(products)):
        comparisons += 1

        if products[i] == products[j]:
            print("Duplicate Product:", products[j])

print("Total Comparisons:", comparisons)
print("Time Complexity: O(n^2)")
print("Space Complexity: O(1)")


# -------------------------------------------------
# M2 - API RATE LIMITER
# -------------------------------------------------

print("\nM2 - API RATE LIMITER")

n = int(input("Enter number of API requests: "))

i = 1
count = 0

while i < n:
    for j in range(i):
        count += 1

    i *= 2

print("Total Audit Operations:", count)
print("Time Complexity: O(n)")
print("Space Complexity: O(1)")


# -------------------------------------------------
# M3 - PRODUCT SEARCH
# -------------------------------------------------

print("\nM3 - PRODUCT SEARCH")

products = [10, 20, 30, 40, 50, 60, 70]

key = int(input("Enter product ID to search: "))

# Linear Search
linear_count = 0
linear_found = False

for i in range(len(products)):
    linear_count += 1

    if products[i] == key:
        print("Linear Search: Product found at position", i + 1)
        linear_found = True
        break

if not linear_found:
    print("Linear Search: Product not found")

print("Linear Search Comparisons:", linear_count)

# Binary Search
low = 0
high = len(products) - 1
binary_count = 0
binary_found = False

while low <= high:
    mid = (low + high) // 2
    binary_count += 1

    if products[mid] == key:
        print("Binary Search: Product found at position", mid + 1)
        binary_found = True
        break

    elif products[mid] < key:
        low = mid + 1

    else:
        high = mid - 1

if not binary_found:
    print("Binary Search: Product not found")

print("Binary Search Comparisons:", binary_count)
print("Linear Search Complexity: O(n)")
print("Binary Search Complexity: O(log n)")


# -------------------------------------------------
# M4 - RECOMMENDATION ENGINE
# -------------------------------------------------

print("\nM4 - RECOMMENDATION ENGINE")

def current_design(n):
    if n <= 1:
        return 1

    return 4 * current_design(n // 2) + n


def proposed_design(n):
    if n <= 1:
        return 1

    return 2 * proposed_design(n // 2) + n


records = int(input("Enter number of records (power of 2): "))

if records < 1 or records & (records - 1):
    print("Please enter a positive power of 2.")
else:
    print("Current Design Operations:", current_design(records))
    print("Proposed Design Operations:", proposed_design(records))

print("Current Design Complexity: O(n^2)")
print("Proposed Design Complexity: O(n log n)")


# -------------------------------------------------
# M5 - SALES ANALYTICS ENGINE
# -------------------------------------------------

print("\nM5 - SALES ANALYTICS ENGINE")

def sales_analytics(n):
    if n <= 1:
        return 1

    return 2 * sales_analytics(n // 2) + n * int(math.log2(n))


sales_records = int(input("Enter sales records (power of 2): "))

if sales_records < 1 or sales_records & (sales_records - 1):
    print("Please enter a positive power of 2.")
else:
    analytics_operations = sales_analytics(sales_records)

    report_operations = (
        3 * sales_records ** 2
        + 10 * sales_records * math.log2(sales_records)
        + 50
    )

    print("Sales Analytics Operations:", analytics_operations)
    print("Report Generator Operations:", int(report_operations))

print("Sales Analytics Complexity: O(n log^2 n)")
print("Report Generator Complexity: O(n^2)")


# -------------------------------------------------
# FINAL SUMMARY
# -------------------------------------------------

print("\n" + "=" * 55)
print("              FINAL SUMMARY")
print("=" * 55)

print("M1 - Duplicate Detection       : O(n^2)")
print("M2 - API Rate Limiter          : O(n)")
print("M3 - Linear Search             : O(n)")
print("M3 - Binary Search             : O(log n)")
print("M4 - Current Recommendation    : O(n^2)")
print("M4 - Proposed Recommendation   : O(n log n)")
print("M5 - Sales Analytics           : O(n log^2 n)")
print("M5 - Report Generator          : O(n^2)")

print("\nShopSphere Scalability Audit Completed!")
print("=" * 55)
