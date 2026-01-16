#V8 of gdp plots
import sys
import glob
import pandas
# we need to import part of matplotlib
# because we are no longer in a notebook
import matplotlib.pyplot as plt

def parse_arguments(argv):
    if len(argv) == 0: # there is always at least 1 argument (the script itself) for sys.argv, but we will input sys.argv[1:] later.
        print("Not enough arguments have been provided") # print some messages to help debug
        print("Usage: python gdp_plots < FILENAMES >")
        print("Options:")
        print("-a : plot all gdp datasets in the data directory.")

# check for -a flag in arguments
    if "-a" in argv:
        filenames = glob.glob("data/*gdp*.csv")
    else:
        filenames = argv[1:]

    if filenames == []:
    # file list is empty (no files found)
        print("No files found in this folder")
        print("Make sure the data is located in the data folder")
    return filenames

def create_plot(filename):
    # read data into a pandas dataframe and transpose
    data = pandas.read_csv(filename, index_col = 'country').T
    if "continent" in data.index:
        data.drop("continent", inplace = True)
    
    # create a plot the transposed data
    ax = data.plot(title = filename)
    
    # set some plot attributes
    ax.set_xlabel("Year")
    ax.set_ylabel("GDP Per Capita")
    # set the x locations and labels
    ax.set_xticks(range(len(data.index)))
    ax.set_xticklabels(data.index, rotation = 45, ha = 'right')
    
    # save the plot with a unique name
    # data/gapminder_gdp_XXX.csv
    split_name1 = filename.split('.')[0] # data/gapminder_gdp_XXX
    split_name2 = split_name1.split('\\')[1] # gapmindr_gdp_XXX
    save_name = 'figs\\' + split_name2 + '.png'
    plt.savefig(save_name)

def create_plots(filenames):
    for filename in filenames:
        create_plot(filename)
    return

def main():
    files = parse_arguments(sys.argv[1:])
    create_plots(files)
    return

if __name__ == '__main__': # if we are running from the cmd line
    # call main
    main()