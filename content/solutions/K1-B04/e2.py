heads = 36
legs = 100
found = False
for dogs in range(heads + 1):
    chickens = heads - dogs
    if 4 * dogs + 2 * chickens == legs:
        print(f"{chickens} gà, {dogs} chó")
        found = True
if not found:
    print("Không có nghiệm")
