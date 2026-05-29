from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Network structure
model = DiscreteBayesianNetwork([
    ("Cold", "Fever"),
    ("Cold", "Cough")
])

# Probabilities
cpd_cold = TabularCPD(
    variable="Cold",
    variable_card=2,
    values=[[0.7], [0.3]]
)

cpd_fever = TabularCPD(
    variable="Fever",
    variable_card=2,
    values=[
        [0.8, 0.2],
        [0.2, 0.8]
    ],
    evidence=["Cold"],
    evidence_card=[2]
)

cpd_cough = TabularCPD(
    variable="Cough",
    variable_card=2,
    values=[
        [0.9, 0.3],
        [0.1, 0.7]
    ],
    evidence=["Cold"],
    evidence_card=[2]
)

model.add_cpds(
    cpd_cold,
    cpd_fever,
    cpd_cough
)

print("Model Valid:",
      model.check_model())

infer = VariableElimination(model)

result = infer.query(
    variables=["Cold"],
    evidence={
        "Fever": 1,
        "Cough": 1
    }
)

print("\nProbability of Cold given Fever and Cough:\n")
print(result)