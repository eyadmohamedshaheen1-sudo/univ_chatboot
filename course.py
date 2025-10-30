class Course:
    def __init__(self, course_name, course_code, hours):
        self.course_name = course_name
        self.course_code = course_code
        self.hours = hours
        self.course_list = []  # child courses
        #self.prerequisites = []  
        #level can be added if needed

    # Recursive weight calculation
    def calculate_weight(self):
        total = self.hours
        for child in self.course_list:
            total += child.calculate_weight()
        return total

    # Return the next available courses based on completed ones
    def get_next_courses(self, completed_courses):
        next_courses = []

        if self.course_name in completed_courses or self.course_code in completed_courses:
            for child in self.course_list:
                next_courses.append(child.course_name)

        for child in self.course_list:
            next_courses.extend(child.get_next_courses(completed_courses))

        # Remove duplicates and already completed courses
        next_courses = list(set(next_courses))
        next_courses = [c for c in next_courses if c not in completed_courses]

        return next_courses

    # Display the tree (for debugging)
    def display(self, level=0):
        #print("  " * level + f"{self.course_name} ({self.hours} hrs) → Weight: {self.calculate_weight()}")
        for child in self.course_list:
            child.display(level + 1)
