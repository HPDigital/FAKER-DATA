"""
FAKER-DATA
"""

#!/usr/bin/env python
# coding: utf-8

# In[1]:


#!pip install Faker


# In[2]:


from faker import Faker
import pandas as pd
import random

# Crear una instancia de Faker
fake = Faker()

# Definir la cantidad de registros que deseas generar
num_registros = 1000

# Crear listas vacías para almacenar los datos
nombres = []
edades = []
emails = []

# Generar los datos falsos
for _ in range(num_registros):
    nombres.append(fake.name())
    edades.append(random.randint(18, 70))  # Edades entre 18 y 70 años
    emails.append(fake.email())

# Crear un DataFrame de pandas con los datos
data = pd.DataFrame({
    'Nombre': nombres,
    'Edad': edades,
    'Email': emails
})

# Mostrar los primeros registros del DataFrame
print(data.head())


# In[3]:


data.head(20)


# In[ ]:




