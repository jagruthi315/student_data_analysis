import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("StudentsPerformance.csv", encoding = "UTF-8")

# ------------------------------------------performing eda-----------------------------------------------------

# print(df.head())
# print(df.tail())
# print(df.describe())
# print(df.info())
# print(df.isnull().sum())
# print(df.duplicated().sum())

# ----------------------------------------MAKING BAR- CHART -------------------------------------------------
# x = df["gender"]
# y = df["writing score"]
# plt.bar(x , y ,  color= "skyblue" )
# plt.title("student writing score analysis")
# plt.xlabel("gender")
# plt.ylabel(" writing score")
# plt.grid( axis='y' , linestyle='--' , alpha=0.7)
# plt.show()



# ------------------------------------------------MAKING GROUPED - BARCHART ---------------------------------------------------
# male = df[df["gender"]=="male"]
# female = df[df["gender"]== "female"]

# male_avg = [ male["math score"].mean(), 
# male["reading score"].mean(),
# male["writing score"].mean()]


# female_avg = [ female["math score"].mean(), 
# female["reading score"].mean(),
# female["writing score"].mean()]

# x = np.arange(3)
# w = 0.4

# plt.bar(x, male_avg, w, label="Male"  , color="skyblue")
# plt.bar(x + w, female_avg, w, label="Female" , color="pink")

# plt.xticks(x + w/2, ["Math", "Reading", "Writing"])
# plt.xlabel("SCORES")
# plt.ylabel("Average Score")
# plt.title("Grouped Bar Plot: Student Performance by Gender")
# plt.legend()

# plt.show()




# ----------------------------------------------------MAKING SCATTER PLOT FOR MALE --------------------------------------


# male = df[df["gender"]=="male"]


# x = male["reading score"]
# y = male["writing score"]



# plt.scatter(x , y,  label="Male"  , color="blue" ,  marker= "x" )


# plt.xlabel("reading score")
# plt.ylabel("writing score")
# plt.title("Scatter plot: Male Student relation between reading and writing score ")
# plt.legend()

# plt.show()


# -----------------------------------------------MAKING  SCATTER PLOT  FOR FEMALE -------------------------------------


# female = df[df["gender"]== "female"]

# x= female["reading score"]
# y= female["writing score"]

# plt.scatter(x, y , color="red" ,  marker= "x"  , label= "Female" )


# plt.xlabel("reading score")
# plt.ylabel("writing score")
# plt.title("Scatter plot: Female Student relation between reading and writing score ")
# plt.legend()

# plt.show()


# ---------------------------------------- MAKING BOX PLOT--------------------------------------------------------------


# y = df[df["gender"]== "male"]["math score"]
# plt.boxplot(y , label="male")
# plt.title("Box Plot")
# plt.ylabel("Math scores")

# plt.show()


# ---------------------------------------MAKING MULTIPLE BOX PLOT---------------------------------------------------------------


male = df[df["gender"] == "male"]["math score"]
female = df[df["gender"] == "female"]["math score"]

plt.boxplot([male, female], labels=["Male", "Female"])
plt.title("Math Score by Gender")
plt.ylabel("Math Score")
plt.show()





