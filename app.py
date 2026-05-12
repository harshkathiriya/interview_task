from flask import Flask, jsonify, request
from data_loader import load_employees
from processor import sort_employees, filter_employees

app = Flask(__name__)


# Get all employees
@app.route("/employees", methods=["GET"])
def get_employees():

    employees = load_employees()

    return jsonify(employees)


# Sort employees by salary ascending
@app.route("/employees/sort", methods=["GET"])
def sort_data():

    employees = load_employees()

    sorted_employees = sort_employees(
        employees,
        field="salary",
        order="asc"
    )

    return jsonify(sorted_employees)


# Search / Filter employees
@app.route("/employees/search", methods=["GET"])
def search_employees():

    employees = load_employees()

    # Get search query from URL
    search_query = request.args.get("search")

    filtered_employees = filter_employees(
        employees,
        search_query
    )

    return jsonify(filtered_employees)


if __name__ == "__main__":
    app.run(debug=True)