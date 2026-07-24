error_count = 0
warning_count = 0

with open("sample.log", "r") as file:
    for line in file:
        if "ERROR" in line:
            error_count +=1
            print(line.strip())
        elif "WARNING" in line:
            warning_count +=1
print()
print(f"Total ERRORs: {error_count}")
print(f"Total WARNINGs: {warning_count}")

