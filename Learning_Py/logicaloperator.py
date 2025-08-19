# And oparator
has_high_income = True
has_good_credits = False

if has_high_income and has_good_credits:
    print("Eligiable for loan")

# OR operator
has_high_income = True
has_good_credits = False

if has_high_income or has_good_credits:
    print("Eligiable for loan")

# NOT operator
has_good_credits = True
has_crimnal_record = False

if has_good_credits and not has_crimnal_record:
    print("Eligiable for loan")
