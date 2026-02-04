import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import CubicSpline

def main():

    # Integers from 0 to 10 inclusive
    x     = np.linspace(0, 10, 11)

    # Get y data values
    y     = f(x)

    # Query points for Interpolation
    xq    = np.linspace(0,10, 110)

    # Linear Interpolation 
    y_lin = interp(x, y, xq)

    # Cubic Spline
    cs    = CubicSpline(x,y)

    y_cs  = cs(xq)

    # Errors
    Relative_error = error(y_lin, y_cs, xq)

    linear_error   = Relative_error[0, :][0]
    cubic_error    = Relative_error[1, :][0]
    new_xq         = Relative_error[2, :][0]

    # Plot data
    plt.figure(1)
    plt.scatter(x, y, label = 'Data')
    plt.plot(xq, y_lin, label = 'Linear Interpolation', linestyle = 'dashed')
    plt.plot(xq, y_cs, label = 'Cubic Spline')
    plt.legend()
    plt.xlabel('x')
    plt.ylabel('y')
    plt.show()

    # Plot Relative Error
    plt.figure(2)
    plt.plot(new_xq, linear_error, label = 'Linear Error', linestyle = 'dashed')
    plt.plot(new_xq, cubic_error, label = 'Cubic Error')
    plt.legend()
    plt.xlabel('x')
    plt.ylabel('Error')
    plt.show()


def error(y_lin, y_cs, x):

    # True Values 
    y = f(x)

    # excise any 0's
    any_zeros = any(y == 0)

    if any_zeros:
        index = np.where(y==0)[0]
        y     = np.delete(y, index)
        y_cs  = np.delete(y_cs, index)
        y_lin = np.delete(y_lin, index)
        x     = np.delete(x, index)

    # Calulate relative errors
    linear_error = np.abs(y_lin - y)/y
    Cubic_error = np.abs(y_cs - y)/y

    # Put in array
    Error = np.array([[linear_error],[Cubic_error],[x]])

    return Error

def f(x):

    f = np.sin(np.pi/2*x) + x/2

    return f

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