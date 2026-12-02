import pandas as pd


def main():
	df = pd.DataFrame(get_data())
	display_data(
		get_avg(df),
		get_students(df),
		top_three(df),
		get_hours(df),
		grade_col(df),
		distribution(df),
	)


def get_data():
	"""Returns data containing stats from a set of students as a dict
	"""    
	data = {
		"student": ["Alice", "Bob", "Charlie", "Diana", "Eve",
					"Frank", "Grace", "Henry", "Iris", "Jack"],
		"course": ["Python", "Python", "SQL", "SQL", "Python",
					"SQL", "Python", "SQL", "Python", "SQL"],
		"score": [92, 78, 85, 91, 88, 72, 95, 68, 84, 90],
		"hours_studied": [20, 12, 18, 22, 15, 8, 25, 10, 16, 19],
		"passed": [True, True, True, True, True, False, True, False, True, True],
	}
	return data


def display_data(avg, students, top, hours, grades, distribution):
	"""Formats and displays various stats of a student body
	"""    
	# format hours so that its rounded to the 0.00 and has an appropriate header and columns
	formatted_hours = (
		hours.rename_axis("status")
		.round(2)
		.rename("avg_hours")
		.to_frame()  # convert series to dataframe
	)

	# format data and add to a list
	sections = [
		("Students per Course", students.rename("count").to_frame()), # convert series to dataframe
		("Top 3 Students by Score", top.reset_index(drop=True)),
		("Average Score per Course", avg.round(2).rename("avg_score").to_frame()),  # convert series to dataframe
		("Average Hours Studied (Passed vs. Failed)", formatted_hours),
		("Student Grades", grades.reset_index(drop=True)),
		("Grade Distribution per Course", distribution),
		]

	# loop through list and display each entry
	for title, content in sections:
			print(f"\n=== {title} ===")
			print(content.to_string(index=title in {
				"Students per Course",
				"Average Score per Course",
				"Average Hours Studied (Passed vs. Failed)",
				"Grade Distribution per Course",
			}))


def get_avg(df):
	"""Returns a series containing the average score grouped by course
	"""    
	return df.groupby("course")["score"].mean()


def get_students(df):
	"""Returns a series containing the amount of students enrolled in each course
	"""    
	return df["course"].value_counts()


def top_three(df):
	"""Returns a dataframe containing the top 3 students' scores and names
	"""    
	return df.nlargest(3, "score")[["student", "score"]]


def get_hours(df):
	"""Returns a series of the average study time grouped by passing and failing students
	"""    
	return (df.groupby("passed")["hours_studied"].mean()).rename(index={True: "passed", False: "failed"})


def grade_col(df):
	"""Generates a new column in the dataframe containing the letter grade for each score and returns a dataframe containing students and their letter grade 
	"""    
	df["grade"] = pd.cut(df["score"], bins=[-1, 69, 79, 89, 100], labels=["F","C","B","A"])
	return df[["student", "grade"]]


def distribution(df):
	"""Returns a dataframe containing the distribution of each letter grade across each course
	"""    
	grades = grade_col(df) # get letter grades
	df["grade"] = grades["grade"]
	return pd.crosstab(df["course"], df["grade"])


if __name__ == "__main__":
	main()
