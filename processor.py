def sort_employees(employees, field, order='asc'):

    reverse = True if order == 'desc' else False

    sorted_employees = sorted(
        employees,
        key=lambda employee: employee[field],
        reverse=reverse
    )

    return sorted_employees


def filter_employees(employees, search_query):

    # Return all employees if search is empty
    if not search_query:
        return employees

    search_query = search_query.lower()

    filtered_employees = []

    for employee in employees:

        # Name partial match
        name_match = search_query in employee["name"].lower()

        # Department exact match
        department_match = (
            employee["department"].lower() == search_query
        )

        if name_match or department_match:
            filtered_employees.append(employee)

    return filtered_employees