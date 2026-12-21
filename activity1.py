temprature = int(input("enter today's temprature in celsius"))



if temprature < 20:
    outfit="jacket"
    print("it is cold today")
    print("wear a",outfit)
else:
    outfit= "t-shirt"
    print("it is warm today.")
    print("wear a :",outfit)


is_raining = input("is it raining today? (yes/no)")




if is_raining == "yes":
    print("bring an umbrella")

wind_speed =int(input("enter the wind speed in km/h :"))

if wind_speed > 30:
    needs_windbreker = "yes"
    print("it is windy today")
    print("wear a windbreaker over you")
else:
    needs_windbreaker = "no"
    print("it is calm today")
    print("no windbreaker needed over you")


has_puddles = input("are there puddles on the ground? (yes/no)")


if has_puddles=="yes":
    shoes="boots"
    print("the ground is wet.")
    print("wear",shoes)
else:
    shoes="sneakers"
    print("the ground is dry.")
    print("wear",shoes)


print("")
print("weather check complete!")


print("===== WEATHER OUTFIT PICKER =====")
print("temprature:",temprature)
print("outfit chosen:", outfit)
print("raining:",is_raining)
print("windbreaker needed:",needs_windbreaker)
print("shoes chosen:",shoes)
print("====================================")


