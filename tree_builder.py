from course import Course

def build_course_tree():
    # Root node
    root = Course("Root", "ROOT", 0)

    # === Level 1: Foundation ===
    math1 = Course("Mathematics 1", "MATH101", 3)
    physics1 = Course("Physics 1", "PHY101", 3)
    intro_prog = Course("Introduction to Programming", "CS101", 3)
    intro_it = Course("Introduction to Information Technology", "IT101", 2)
    english = Course("English Communication Skills", "ENG101", 2)

    # === Level 2: Core Basics ===
    math2 = Course("Mathematics 2", "MATH102", 3)
    discrete_math = Course("Discrete Mathematics", "MATH201", 3)
    oop = Course("Object-Oriented Programming", "CS201", 3)
    digital_logic = Course("Digital Logic Design", "CS202", 3)
    data_struct = Course("Data Structures", "CS203", 3)
    computer_org = Course("Computer Organization", "CS204", 3)
    linear_alg = Course("Linear Algebra", "MATH202", 3)
    probability = Course("Probability and Statistics", "MATH203", 3)

    # === Level 3: Core CS ===
    algorithms = Course("Algorithms", "CS301", 3)
    databases = Course("Database Systems", "CS302", 3)
    os = Course("Operating Systems", "CS303", 3)
    computer_networks = Course("Computer Networks", "CS304", 3)
    software_eng = Course("Software Engineering", "CS305", 3)
    human_computer = Course("Human-Computer Interaction", "CS306", 2)
    computer_arch = Course("Computer Architecture", "CS307", 3)
    embedded_sys = Course("Embedded Systems", "CS308", 3)

    # === Level 4: AI & Advanced Topics ===
    ai = Course("Artificial Intelligence", "AI401", 3)
    ml = Course("Machine Learning", "AI402", 3)
    dl = Course("Deep Learning", "AI403", 3)
    nlp = Course("Natural Language Processing", "AI404", 3)
    computer_vision = Course("Computer Vision", "AI405", 3)
    data_mining = Course("Data Mining", "AI406", 3)
    robotics = Course("Robotics", "AI407", 3)
    expert_systems = Course("Expert Systems", "AI408", 3)
    knowledge_engineering = Course("Knowledge Engineering", "AI409", 3)

    # === Level 5: Networking, Security, and Systems ===
    cyber = Course("Cyber Security", "CS501", 3)
    ethical_hacking = Course("Ethical Hacking", "CS502", 3)
    network_security = Course("Network Security", "CS503", 3)
    cloud = Course("Cloud Computing", "CS504", 3)
    distributed_sys = Course("Distributed Systems", "CS505", 3)
    virtualization = Course("Virtualization Technologies", "CS506", 3)
    wireless_networks = Course("Wireless Networks", "CS507", 3)
    mobile_app = Course("Mobile Application Development", "CS508", 3)

    # === Level 6: Data & Business Intelligence ===
    big_data = Course("Big Data Analytics", "DS601", 3)
    data_warehousing = Course("Data Warehousing", "DS602", 3)
    business_intel = Course("Business Intelligence", "DS603", 3)
    data_visualization = Course("Data Visualization", "DS604", 3)
    data_governance = Course("Data Governance", "DS605", 3)

    # === Level 7: Software & Cloud Specializations ===
    web_dev = Course("Web Development", "CS701", 3)
    api_design = Course("API Design and Integration", "CS702", 3)
    devops = Course("DevOps Engineering", "CS703", 3)
    software_testing = Course("Software Testing", "CS704", 3)
    mobile_cloud = Course("Mobile Cloud Computing", "CS705", 3)

    # === Level 8: Projects & Professional Development ===
    research_methods = Course("Research Methods", "CS801", 2)
    project_mgmt = Course("Project Management", "CS802", 3)
    tech_entrepreneurship = Course("Technology Entrepreneurship", "CS803", 2)
    internship = Course("Internship", "CS804", 2)
    graduation_project = Course("Graduation Project", "CS899", 3)

    # === Relationships ===
    root.course_list.extend([math1, physics1, intro_prog, intro_it, english])

    # Foundation → Core
    math1.course_list.extend([math2, discrete_math])
    physics1.course_list.append(computer_org)
    intro_prog.course_list.extend([oop, data_struct, web_dev])
    intro_it.course_list.append(digital_logic)

    # Core → Core Advanced
    math2.course_list.extend([linear_alg, probability])
    oop.course_list.extend([algorithms, databases, software_eng])
    data_struct.course_list.extend([algorithms, ai, software_eng])
    computer_org.course_list.append(computer_arch)
    computer_arch.course_list.extend([os, embedded_sys])
    os.course_list.extend([computer_networks, cyber])
    digital_logic.course_list.append(embedded_sys)

    # Core → AI Path
    algorithms.course_list.extend([ai, data_mining, robotics])
    ai.course_list.extend([ml, expert_systems, knowledge_engineering])
    ml.course_list.extend([dl, nlp, computer_vision])
    dl.course_list.append(robotics)
    nlp.course_list.append(computer_vision)
    data_mining.course_list.append(big_data)

    # Math support
    linear_alg.course_list.extend([ml, computer_vision])
    probability.course_list.extend([data_mining, ai])

    # Networking & Security
    computer_networks.course_list.extend([network_security, wireless_networks])
    cyber.course_list.extend([ethical_hacking, network_security])
    network_security.course_list.append(cloud)
    cloud.course_list.extend([distributed_sys, virtualization, mobile_cloud])
    distributed_sys.course_list.append(devops)
    virtualization.course_list.append(devops)

    # Data & BI
    big_data.course_list.extend([data_warehousing, business_intel])
    business_intel.course_list.extend([data_visualization, data_governance])

    # Software / Cloud paths
    web_dev.course_list.extend([api_design, software_testing, devops])
    software_eng.course_list.extend([project_mgmt, graduation_project])
    devops.course_list.append(mobile_app)

    # Professional level
    project_mgmt.course_list.extend([research_methods, tech_entrepreneurship])
    graduation_project.course_list.append(internship)

    return root


# === Helpers ===
def find_course_by_name(root, name):
    if root.course_name == name:
        return root
    for child in root.course_list:
        result = find_course_by_name(child, name)
        if result:
            return result
    return None


def get_all_courses(root):
    all_courses = []
    visited = set()

    def traverse(node):
        if node.course_name == "Root":
            pass
        elif node.course_name not in visited:
            visited.add(node.course_name)
            all_courses.append(node.course_name)

        for c in node.course_list:
            if c.course_name not in visited:
                traverse(c)

    traverse(root)
    return all_courses