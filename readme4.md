# Bayesian Network for Disease Diagnosis

## Objective

To explore the tools used for modelling, problem representation, and inferencing using Bayesian Networks and implement a simple disease diagnosis system.

## Introduction

A Bayesian Network is a probabilistic graphical model that represents variables and their dependencies using a directed acyclic graph (DAG). It helps in reasoning under uncertainty and making predictions based on available evidence.

## Tools for Bayesian Networks

### 1. GeNIe

GeNIe is a graphical tool used for building and analyzing Bayesian Networks and decision networks. It provides a user-friendly interface for creating models and performing inference.

### 2. Netica

Netica is a software tool used for constructing Bayesian Networks and performing probabilistic reasoning.

### 3. pgmpy

pgmpy is a Python library that supports the creation, learning, and inference of Bayesian Networks.

### 4. bnlearn

bnlearn is a library used for learning Bayesian Network structures and performing probabilistic inference.

## Problem Representation

In this project, a disease diagnosis system is modeled using three variables:

* Cold
* Fever
* Cough

Relationships:

Cold → Fever

Cold → Cough

The network represents that the occurrence of Cold influences the probability of Fever and Cough.

## Inferencing

Inference is the process of calculating the probability of unknown variables using known evidence.

Example:

Evidence:

* Fever = True
* Cough = True

Query:

* Probability of Cold

The Bayesian Network updates the probability of Cold based on the observed symptoms.

## Implementation

The network was implemented using the pgmpy Python library. Conditional Probability Tables (CPTs) were defined for each variable, and inference was performed using Variable Elimination.

## How to Run

python3 bayes.py

## Conclusion

Bayesian Networks provide an effective way to represent uncertain knowledge and perform probabilistic reasoning. They are widely used in medical diagnosis, recommendation systems, risk analysis, and decision support systems.

## Output

In screenshots folder