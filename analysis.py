import marimo

__generated_with = "0.9.14"
app = marimo.App(width="medium")


@app.cell
def __():
    # Email: 24f3004473@ds.study.iitm.ac.in
    # This notebook demonstrates interactive data analysis with Marimo
    # showing relationships between variables using reactive cells
    import marimo as mo
    import numpy as np
    return mo, np


@app.cell
def __(mo):
    # Interactive slider widget for sample size
    # This slider controls the number of data points to generate
    # Range: 10 to 500 samples
    sample_size_slider = mo.ui.slider(
        start=10,
        stop=500,
        step=10,
        value=100,
        label="Sample Size"
    )
    return sample_size_slider,


@app.cell
def __(mo, sample_size_slider):
    # Display the slider widget
    # This cell shows the interactive control to the user
    mo.md(f"""
    ## Interactive Data Analysis
    
    Adjust the sample size using the slider below:
    
    {sample_size_slider}
    """)
    return


@app.cell
def __(np, sample_size_slider):
    # Data Flow: This cell depends on sample_size_slider
    # Generates random data based on the slider value
    # Creates a relationship: y = 2x + noise
    
    n_samples = sample_size_slider.value
    
    # Generate synthetic data
    np.random.seed(42)
    x_data = np.linspace(0, 10, n_samples)
    noise = np.random.normal(0, 1, n_samples)
    y_data = 2 * x_data + noise
    
    # Calculate statistics
    correlation = np.corrcoef(x_data, y_data)[0, 1]
    mean_x = np.mean(x_data)
    mean_y = np.mean(y_data)
    
    return correlation, mean_x, mean_y, n_samples, noise, x_data, y_data


@app.cell
def __(mo, n_samples, correlation, mean_x, mean_y):
    # Data Flow: This cell depends on n_samples, correlation, mean_x, mean_y
    # Creates dynamic markdown output that updates reactively
    
    # Visual indicator based on sample size
    sample_indicator = '🟢' * min(n_samples // 50, 10)
    
    mo.md(f"""
    ## Analysis Results
    
    ### Dataset Summary
    {sample_indicator}
    
    - **Number of samples**: {n_samples}
    - **Correlation coefficient**: {correlation:.4f}
    - **Mean X**: {mean_x:.2f}
    - **Mean Y**: {mean_y:.2f}
    
    ### Interpretation
    
    The data shows a {"strong" if abs(correlation) > 0.8 else "moderate" if abs(correlation) > 0.5 else "weak"} 
    {"positive" if correlation > 0 else "negative"} correlation between X and Y variables.
    
    As you adjust the sample size slider, all these statistics update reactively!
    """)
    return sample_indicator,


@app.cell
def __(mo, x_data, y_data):
    # Data Flow: This cell depends on x_data and y_data
    # Creates a scatter plot visualization
    
    import matplotlib.pyplot as plt
    
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(x_data, y_data, alpha=0.5, s=20)
    ax.plot(x_data, 2 * x_data, 'r--', label='True relationship: y = 2x')
    ax.set_xlabel('X Variable')
    ax.set_ylabel('Y Variable')
    ax.set_title('Relationship Between X and Y Variables')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    mo.mpl.interactive(fig)
    return ax, fig, plt


@app.cell
def __(mo):
    # Documentation cell explaining the notebook structure
    mo.md("""
    ---
    
    ## About This Notebook
    
    This interactive notebook demonstrates:
    
    1. **Reactive Computation**: Cells automatically update when dependencies change
    2. **Interactive Widgets**: Slider control for dynamic parameter adjustment
    3. **Data Flow**: Clear variable dependencies between cells
    4. **Dynamic Visualization**: Charts and statistics that respond to user input
    
    ### Cell Dependencies
    
    - Cell 2: Creates the slider widget
    - Cell 3: Displays the slider
    - Cell 4: Generates data based on slider value
    - Cell 5: Computes and displays statistics from generated data
    - Cell 6: Creates visualization from generated data
    
    Try adjusting the slider to see all cells update automatically!
    """)
    return


if __name__ == "__main__":
    app.run()
