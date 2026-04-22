# Import all the functions and constants from plottingUtils
# It is convenient to put plottingUtils.py in the PYTHONPATH
from plottingUtils import * 

# Use the style paper, defined in USERS\.maplotlib\stylelib\paper.mplstyle
usePltStyle('paper')


prepSaveFig(fig,'test.pdf',width_ax=IEEE_1COL_WIDTH,height_ax=IEEE_1COL_WIDTH/AR,style='paper')