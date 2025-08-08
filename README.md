Data Visualization with Matplotlib
This Python script provides a simple and effective way to generate line and bar charts from data stored in a CSV file. Using the powerful pandas library for data manipulation and matplotlib for plotting, this tool allows for quick and customizable visualizations.

🚀 Features
CSV Data Input: Easily reads data from a specified CSV file.

Multiple Plot Types: Supports both line graphs and bar charts.

Customizable Axes: Specify which columns from the CSV to use for the X and Y axes.

Plot Styling: Automatically adds titles, labels, a grid, and rotates X-axis labels for better readability.

Save to File: Saves the generated plot as a PNG image file.

Error Handling: Includes checks for file existence and valid column names.

⚙️ Requirements
Make sure you have the required Python libraries installed. You can install them using pip:

Bash

pip install pandas matplotlib
Usage
To use this script, follow these steps:

Place your CSV file in the same directory as the script, or provide the full path to it.

Open the Python script (Data Visualization with Matplotlib.py) in a text editor.

Modify the User Configuration section within the if __name__ == '__main__': block to match your data and desired output.

Python

# --- User Configuration ---
# 1. Specify the path to your CSV file
csv_file = 'your_data.csv'

# 2. Specify the columns for the X and Y axes
x_axis_col = 'ColumnForX'
y_axis_col = 'ColumnForY'

# 3. Choose the plot type: 'line' or 'bar'
chart_type = 'line'

# 4. Define the output image file name
output_file = 'my_plot.png'
Run the script from your terminal:

Bash

python "Data Visualization with Matplotlib.py"
The script will generate the plot and save it as the specified output file in the same directory.

Function Definition
The core of this project is the generate_plot_from_csv function.

Python

generate_plot_from_csv(csv_path, x_column, y_column, plot_type='line', output_filename='plot.png')
Parameters
Parameter	Type	Description	Default
csv_path	str	The file path to the CSV file.	
x_column	str	The name of the column to use for the x-axis.	
y_column	str	The name of the column to use for the y-axis.	
plot_type	str	The type of plot to generate ('line' or 'bar').	'line'
output_filename	str	The name of the file to save the plot image to.	'plot.png'

Export to Sheets
Examples
The script includes two examples that use a sample_dataset.csv file.

Example 1: Monthly Revenue Line Chart
This example generates a line chart showing revenue over several months.

Configuration:

Python

generate_plot_from_csv(
    csv_path='sample_dataset.csv',
    x_column='Month',
    y_column='Revenue',
    plot_type='line',
    output_filename='monthly_revenue_line_chart.png'
)
Example 2: Monthly Units Sold Bar Chart
This example generates a bar chart to visualize the number of units sold each month.

Configuration:

Python

generate_plot_from_csv(
    csv_path='sample_dataset.csv',
    x_column='Month',
    y_column='UnitsSold',
    plot_type='bar',
    output_filename='monthly_units_sold_bar_chart.png'
)
