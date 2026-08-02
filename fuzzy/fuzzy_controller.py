import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

error = ctrl.Antecedent(np.arange(-10,11,1),'error')

change = ctrl.Consequent(np.arange(-50,51,1),'change')

error['cold'] = fuzz.trimf(error.universe,[-10,-10,0])
error['ok'] = fuzz.trimf(error.universe,[-2,0,2])
error['hot'] = fuzz.trimf(error.universe,[0,10,10])

change['increase'] = fuzz.trimf(change.universe,[0,50,50])
change['none'] = fuzz.trimf(change.universe,[-5,0,5])
change['decrease'] = fuzz.trimf(change.universe,[-50,-50,0])

rule1 = ctrl.Rule(error['cold'],change['increase'])
rule2 = ctrl.Rule(error['ok'],change['none'])
rule3 = ctrl.Rule(error['hot'],change['decrease'])

controller = ctrl.ControlSystem([rule1,rule2,rule3])

simulator = ctrl.ControlSystemSimulation(controller)

def fuzzy_adjust(err):

    simulator.input['error']=err

    simulator.compute()

    return simulator.output['change']