import requests
import statistics
import matplotlib.pyplot as plt

response = requests.get("http://127.0.0.1:5000/students")
response.raise_for_status()
students = response.json()
scores = [student["score"] for student in students]
mean_score = statistics.mean(scores)
print("Student scores :  ", scores)
print("Mean score:  ", mean_score)

names = [student["name"] for student in students]

plt.bar(names, scores)
plt.title("Student scores")
plt.xlabel("Students")
plt.ylabel("Scores")

plt.tight_layout()
plt.savefig("student_data.png")
plt.show()