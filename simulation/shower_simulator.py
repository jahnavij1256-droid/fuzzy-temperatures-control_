from fuzzy.fuzzy_controller import fuzzy_adjust
from ml.predict import predict_temperature

desired = 38

current = 30

hot = 50

cold = 50

for i in range(15):

    error = desired-current

    valve_change = fuzzy_adjust(error)

    hot += valve_change*0.2
    cold -= valve_change*0.2

    current = predict_temperature(current,desired,hot,cold)

    print(f"Step {i+1}")

    print("Temperature:",round(current,2))

    print("Hot Valve:",round(hot,2))

    print("Cold Valve:",round(cold,2))

    print("----------------")