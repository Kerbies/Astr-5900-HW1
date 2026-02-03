import numpy as np
import matplotlib.pyplot as plt

def main():
    # define file name
    file_name = "HW01_data.txt"

    # get data from txt as a np array
    data = np.genfromtxt(file_name, skip_header=1)

    # Get x and y
    x = data[:, 0]
    y = data[:, 1]

    # Define number of query points
    num_x = np.size(x)
    num_query_points = 10*num_x

    # Define query points
    xq = np.linspace(x[0], x[-1], num_query_points)

    
    g = interp(x, y, xq)

    # Plot data points on top of interpolation
    plt.plot(xq, g, linestyle = 'dashed', label = 'Interpolated Data')
    plt.scatter(x, y, marker = 'o', label = 'Original Data')
    plt.legend()
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

def interp(x, y, xq):
    # Get number of points in sample data 
    num_y  = np.size(y)
    num_xq = np.size(xq)

    # Initialize interpolated data 
    g = np.zeros((num_xq, 1))

    for i in range(num_y-1):

        # Define slope for the ith function
        a = ( y[i+1] - y[i] ) / ( x[i+1] - x[i] )

        # Define b
        b = y[i]

        # Define x_i
        x_i = x[i]

        # Domain for this linear interpolation
        D = [x_i, x[i+1]]

        Truth_table = (xq <= D[1]) & (xq >= D[0])
        Indicies = np.where(Truth_table == True)[0]
        
        for j in Indicies:
            
            g[j] = a * ( xq[j] - x_i ) + b

        

    return g


if __name__ == "__main__":
    main()
