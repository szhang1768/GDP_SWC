#V5 of gdp_plots
import sys
import pandas
# we need to import part of matplotlib
# because we are no longer in a notebook
import matplotlib.pyplot as plt

for filename in sys.argv[1:]:

    # read data into a pandas dataframe and transpose
    data = pandas.read_csv(filename, index_col = 'country').T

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
    split_name2 = split_name1.split("\\")[1] # gapmindr_gdp_XXX
    save_name = 'figs\\' + split_name2 + '.png'
    plt.savefig(save_name)