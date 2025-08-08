import pandas as pd
import matplotlib.pyplot as plt

def generate_plot_from_csv(csv_path, x_column, y_column, plot_type='line', output_filename='plot.png'):
    """
    Reads data from a CSV file and generates a line or bar plot, saving it as an image.

    Args:
        csv_path (str): The file path to the CSV file.
        x_column (str): The name of the column to use for the x-axis.
        y_column (str): The name of the column to use for the y-axis.
        plot_type (str): The type of plot to generate ('line' or 'bar').
        output_filename (str): The name of the file to save the plot image to.
    """
    try:
        # Read the CSV file into a pandas DataFrame
        # A DataFrame is like a table, making it easy to work with structured data.
        data = pd.read_csv(csv_path)

        # --- Data Validation ---
        if x_column not in data.columns:
            print(f"Error: X-axis column '{x_column}' not found in the CSV file.")
            return
        if y_column not in data.columns:
            print(f"Error: Y-axis column '{y_column}' not found in the CSV file.")
            return

        # --- Plot Creation ---
        # Set up the plot figure and axes
        plt.figure(figsize=(10, 6)) # Defines the size of the plot window in inches

        # Generate the selected plot type
        if plot_type == 'bar':
            plt.bar(data[x_column], data[y_column], color='skyblue')
            print(f"Generating a bar chart from '{csv_path}'...")
        elif plot_type == 'line':
            plt.plot(data[x_column], data[y_column], marker='o', linestyle='-', color='coral')
            print(f"Generating a line graph from '{csv_path}'...")
        else:
            print(f"Error: Invalid plot type '{plot_type}'. Please choose 'line' or 'bar'.")
            return

        # --- Styling and Labels ---
        # Add titles and labels for clarity
        plt.title(f'{y_column} vs. {x_column}', fontsize=16)
        plt.xlabel(x_column, fontsize=12)
        plt.ylabel(y_column, fontsize=12)
        plt.xticks(rotation=45, ha='right') # Rotate x-axis labels for better readability
        plt.grid(True, which='both', linestyle='--', linewidth=0.5) # Add a grid for easier reading
        plt.tight_layout() # Adjusts plot to ensure everything fits without overlapping

        # --- Saving the Plot ---
        # Save the figure to a file
        plt.savefig(output_filename)
        print(f"Plot successfully saved as '{output_filename}'")

    except FileNotFoundError:
        print(f"Error: The file '{csv_path}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# --- Main execution block ---
if __name__ == '__main__':
    # --- User Configuration ---
    # 1. Specify the path to your CSV file
    csv_file = 'sample_dataset.csv'

    # 2. Specify the columns for the X and Y axes
    x_axis_col = 'Month'
    y_axis_col = 'Revenue'

    # 3. Choose the plot type: 'line' or 'bar'
    chart_type = 'line'
    
    # 4. Define the output image file name
    output_file = 'monthly_revenue_line_chart.png'

    # Generate the first plot (line chart)
    generate_plot_from_csv(csv_file, x_axis_col, y_axis_col, chart_type, output_file)

    # --- Example 2: Generate a bar chart for different data ---
    print("\n--- Generating a second example ---")
    y_axis_col_2 = 'UnitsSold'
    chart_type_2 = 'bar'
    output_file_2 = 'monthly_units_sold_bar_chart.png'
    
    # Generate the second plot (bar chart)
    generate_plot_from_csv(csv_file, x_axis_col, y_axis_col_2, chart_type_2, output_file_2)
