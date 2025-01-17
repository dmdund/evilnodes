# **Evil Nodes**

## **Overview**

*The attacker thinks in graphs, and the defender thinks in lists.* The **Evil Nodes** project bridges this gap by applying **graph theory** to complex datasets of security logs, helping to uncover hidden relationships and dependencies.

This project was inspired by the challenge of visualizing complex relationships between interdependent data points. A classic example involves a compromised identity with privileged access. After gaining initial access, threat actors often establish persistence by creating additional accounts and impersonating legitimate users to access applications. While identifying a single compromised identity is straightforward, tracing the cascading relationships and downstream dependencies is significantly more challenging. **Evil Nodes** tackles this problem by visualizing these relationships using graph theory.

[**Demo**](https://evilnodes.com/)

## **Key Features**

- **Graph-Based Relationship Analysis:**
  Builds relationships between data points using **closed neighborhood** and **Breadth-First Search (BFS)** algorithms.

- **Interactive Visualization:**
  Displays nodes in a circular layout, allowing users to explore relationships by clicking on individual nodes.

- **Customizable Search Modes:**
  Supports two search modes:
  - **Closed Neighborhood:** Identifies all nodes directly connected to a selected node.
  - **Breadth-First Search (BFS):** Traverses from a root node to all its connected nodes, both direct and indirect.


## **Generating Sample Data**

To generate sample data for testing, you can use the `log_generator.py` script located in the `sample_files` directory. This script allows you to create a CSV file with random log entries.

## **How It Works**

1. **Input Data:**
   - Upload a `.csv` file containing three columns: `source`, `destination`, and `action`.
   - Example rows:
     ```csv
     User1, User2, Created Account
     User2, Application2, Logged In
     ```

2. **Data Parsing:**
   - The application parses the uploaded file and creates a graph-based representation of the data.
   - Nodes are displayed in a circular layout for clear visualization.

3. **Interactive Exploration:**
   - Clicking on a node reveals all directly connected nodes.
   - Enabling the **BFS mode** displays the selected node as the root of a tree, followed by all its connected nodes.

## **Limitations**

- **Default Search:** Upon initial upload, the search defaults to **Closed Neighborhood** mode.
- **Search Modes:** Only supports **Closed Neighborhood** and **Breadth-First Search**.
- **File Format Requirements:** Requires `.csv` files with column headers and three specific data points: `source`, `target`, and `label`.
- **Performance Constraints:**
  - Transitioning between dynamic search modes and node interactions may increase **Interaction to Next Paint (INP)** latency for large datasets.
  - The browser may encounter memory issues with large files. Testing has shown stability for files with up to 5000 rows.

## **Usage Instructions**

1. **Upload the File:**
   Use the application’s interface to upload your `.csv` file.
   
2. **Prepare Your Dataset:**
   Ensure your `.csv` file has the required format with the following columns:
   - **source:** The starting point of a relationship.
   - **destination:** The endpoint of a relationship.
   - **action:** The nature of the relationship.
   - ![image](https://github.com/user-attachments/assets/951064d7-15f9-49d3-ad90-f6cae0c1a33a)

3. **Explore the Graph:**
   - Click on any node to view its direct connections.
   - Toggle the **BFS switch** to explore deeper relationships.
   - ![image](https://github.com/user-attachments/assets/e3b97356-449f-4a92-b84c-b31ef7f1bb82)
   - ![image](https://github.com/user-attachments/assets/43e62744-760e-4583-8cb0-9f9cb076d321)

4. **Analyze Results:**
   Use the visual representation to trace relationships.


### **Contributions**
Contributions, bug reports, and feature requests are welcome. Please submit them via the [GitHub issues page](#).

### **License**
This project is licensed under the [MIT License](LICENSE).
