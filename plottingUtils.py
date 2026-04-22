import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import rcParams
from pathlib import Path
from matplotlib import rc_context

PICA_TO_INCH = 1/6
IEEE_1COL_WIDTH = 21*PICA_TO_INCH
IEEE_2COL_WIDTH = 43*PICA_TO_INCH

def usePltStyle(style):
    plt.style.use('paper')
    plt.style.reload_library()

def get_user_stylelib_dir():
    """Return the user stylelib directory."""
    try:
        config_dir = Path(mpl.get_configdir())
    except AttributeError:
        config_dir = Path.home() / ".matplotlib"
    return config_dir / "stylelib"

def adapt_figure(fig, style):
    """
    Adapt an existing matplotlib figure to a style defined in a .mplstyle file.

    Parameters
    ----------
    fig : matplotlib.figure.Figure
        The figure to adapt.
    style_file : str
        Path to the .mplstyle file.
    """
    
    import matplotlib
    
    # style_file = mpl.get_configdir() + '\\stylelib\\' + style_name + '.mplstyle' # resolves the path automatically looking for mplstyle in C:\Users\USERNAME\.matplotlib\stylelib for Windows
    
    stylelib_dir = get_user_stylelib_dir()
    style_file = stylelib_dir / f"{style}.mplstyle"
    
    if not style_file.exists():
        raise FileNotFoundError(f"Style '{style}' not found at {style_file}")

    with rc_context(fname=str(style_file)):
        # --- Figure properties ---
        # fig.set_facecolor(matplotlib.rcParams.get('figure.facecolor', 'white'))
        # fig.set_edgecolor(matplotlib.rcParams.get('figure.edgecolor', 'white'))
        # fig.set_dpi(matplotlib.rcParams.get('figure.dpi', 100))
        
        # --- Global font update for all existing text elements ---
        # font = {
        #     'family': matplotlib.rcParams.get('font.family', 'serif'),
        #     'style': matplotlib.rcParams.get('font.style', 'normal'),
        #     'variant': matplotlib.rcParams.get('font.variant', 'normal'),
        #     'weight': matplotlib.rcParams.get('font.weight', 'normal'),
        #     'stretch': matplotlib.rcParams.get('font.stretch', 'normal'),
        #     'size': matplotlib.rcParams.get('font.size', 6)
        # }
        # for text in fig.findobj(match=matplotlib.text.Text):
        #     text.set_fontfamily(font['family'])
        #     text.set_fontstyle(font['style'])
        #     text.set_fontvariant(font['variant'])
        #     text.set_fontweight(font['weight'])
        #     text.set_fontstretch(font['stretch'])
        #     text.set_fontsize(font['size'])
        


        # Update rcParams temporarily
        font = {
            'family': matplotlib.rcParams.get('font.family', 'serif'),
            'style': matplotlib.rcParams.get('font.style', 'normal'),
            'variant': matplotlib.rcParams.get('font.variant', 'normal'),
            'weight': matplotlib.rcParams.get('font.weight', 'normal'),
            'stretch': matplotlib.rcParams.get('font.stretch', 'normal'),
            'size': matplotlib.rcParams.get('font.size', 6)
        }
        
        # Ensure 'family' is a string, not list
        if isinstance(font['family'], (list, tuple)):
            font['family'] = font['family'][0]
        
        # Update rcParams so future text elements inherit
        matplotlib.rcParams.update({
            'font.family': font['family'],
            'font.style': font['style'],
            'font.variant': font['variant'],
            'font.weight': font['weight'],
            'font.stretch': font['stretch'],
            'font.size': font['size']
        })
        
        # Now update existing text objects
        for text in fig.findobj(match=matplotlib.text.Text):
            text.set_fontproperties(matplotlib.font_manager.FontProperties(
                family=font['family'],
                style=font['style'],
                variant=font['variant'],
                weight=font['weight'],
                stretch=font['stretch'],
                size=font['size']
            ))
        
        # For axis labels, titles, legends etc., also update directly
        for ax in fig.get_axes():
            ax.title.set_fontproperties(matplotlib.font_manager.FontProperties(**font))
            ax.xaxis.label.set_fontproperties(matplotlib.font_manager.FontProperties(**font))
            ax.yaxis.label.set_fontproperties(matplotlib.font_manager.FontProperties(**font))
            legend = ax.get_legend()
            if legend:
                legend.set_title(legend.get_title().get_text(), prop=matplotlib.font_manager.FontProperties(**font))

        
        # Iterate over all axes in the figure
        for ax in fig.get_axes():
            
            iscolorbar = hasattr(ax, "_colorbar") and isinstance(ax._colorbar, mpl.colorbar.Colorbar)
            
            for txt in ax.texts:  # ax.texts stores all text objects added by plt.text()
                txt.set_fontsize(4)
            
            # --- Axes face and spines ---
            ax.set_facecolor(matplotlib.rcParams.get('axes.facecolor', 'white'))
            for spine in ax.spines.values():
                spine.set_edgecolor(matplotlib.rcParams.get('axes.edgecolor', 'black'))
                spine.set_linewidth(matplotlib.rcParams.get('axes.linewidth', 0.8))
            
            # --- Title and labels ---
            ax.set_title(
                ax.get_title(),
                fontsize=matplotlib.rcParams.get('axes.titlesize', 'large'),
                fontweight=matplotlib.rcParams.get('axes.titleweight', 'normal'),
                color=matplotlib.rcParams.get('axes.titlecolor', 'auto')
            )
            ax.set_xlabel(
                ax.get_xlabel(),
                fontsize=matplotlib.rcParams.get('axes.labelsize', 'medium'),
                fontweight=matplotlib.rcParams.get('axes.labelweight', 'normal'),
                color=matplotlib.rcParams.get('axes.labelcolor', 'black')
            )
            ax.set_ylabel(
                ax.get_ylabel(),
                fontsize=matplotlib.rcParams.get('axes.labelsize', 'medium'),
                fontweight=matplotlib.rcParams.get('axes.labelweight', 'normal'),
                color=matplotlib.rcParams.get('axes.labelcolor', 'black')
            )
            
            # --- Grid ---
            if iscolorbar:
                ax.grid(visible=False)
            else:
                x_grid_visible = any(line.get_visible() for line in ax.get_xgridlines())
                y_grid_visible = any(line.get_visible() for line in ax.get_ygridlines())
                if x_grid_visible and not y_grid_visible:
                    visible=True
                    axis='x'
                elif y_grid_visible and not x_grid_visible:
                    visible=True
                    axis='y'
                elif x_grid_visible and y_grid_visible:
                    visible=True
                    axis='both'
                elif not x_grid_visible and not y_grid_visible:
                    visible=False
                    axis='both'
                
                if not x_grid_visible and not y_grid_visible:
                    ax.grid(visible=False) # If any kwargs are supplied, it is assumed you want the grid on and visible will be set to True.
                else:
                    ax.grid(visible=visible,#matplotlib.rcParams.get('axes.grid', True),
                            which=matplotlib.rcParams.get('grid.which', 'major'),
                            axis=axis,
                            color=matplotlib.rcParams.get('grid.color', '#b0b0b0'),
                            linestyle=matplotlib.rcParams.get('grid.linestyle', ':'),
                            linewidth=matplotlib.rcParams.get('grid.linewidth', 0.8),
                            alpha=matplotlib.rcParams.get('grid.alpha', 1.0)
                )
            
            # --- Ticks ---
            if iscolorbar:
                for axis, xticks in zip(['x','y'], [True, True]):
                    ax.tick_params(
                        axis=axis,
                        which='major',
                        direction=matplotlib.rcParams.get(f'{axis}tick.direction', 'inout'),
                        length=matplotlib.rcParams.get(f'{axis}tick.major.size', 3.5),
                        width=matplotlib.rcParams.get(f'{axis}tick.major.width', 0.8),
                        pad=matplotlib.rcParams.get(f'{axis}tick.major.pad', 3.5),
                        color=matplotlib.rcParams.get(f'{axis}tick.color', 'black'),
                        labelsize=matplotlib.rcParams.get(f'{axis}tick.labelsize', 'medium')
                    )
                    ax.tick_params(
                        axis=axis,
                        which='minor',
                        direction=matplotlib.rcParams.get(f'{axis}tick.direction', 'inout'),
                        length=matplotlib.rcParams.get(f'{axis}tick.minor.size', 2),
                        width=matplotlib.rcParams.get(f'{axis}tick.minor.width', 0.6),
                        pad=matplotlib.rcParams.get(f'{axis}tick.minor.pad', 3.4),
                        color=matplotlib.rcParams.get(f'{axis}tick.color', 'black'),
                        labelsize=matplotlib.rcParams.get(f'{axis}tick.labelsize', 'small')
                    )
                
                # Attempting to resize colorbar to match the first axis of the figure in height for vertical colorbars and in width for horizontal ones
                # pos_cb = ax.get_position()
                # for eje in fig.get_axes():
                #     if not hasattr(eje, "_colorbar"):
                #         pos_ax = eje.get_position()
                #         break
                # if ax._colorbar.orientation == 'vertical':
                #     ax.set_position([pos_cb.x0, pos_ax.y0, pos_cb.width, pos_ax.height])
                # else:  # horizontal
                #     ax.set_position([pos_ax.x0, pos_cb.y0, pos_ax.width, pos_cb.height])  
                    
            else:
                
                pass # I WANTED TO DIFFERENTIATE BTW HAVING TWO XAXIS OR YAXIS TO HAVE DIFFERENT TICKS ABOVE AND BELOW. DIDNT MANAGE YET
            
                
                # for axis, xticks in zip(['x','y'], [True, True]):
                #     ax.tick_params(
                #         axis=axis,
                #         which='major',
                #         direction=matplotlib.rcParams.get(f'{axis}tick.direction', 'inout'),
                #         length=matplotlib.rcParams.get(f'{axis}tick.major.size', 3.5),
                #         width=matplotlib.rcParams.get(f'{axis}tick.major.width', 0.8),
                #         pad=matplotlib.rcParams.get(f'{axis}tick.major.pad', 3.5),
                #         color=matplotlib.rcParams.get(f'{axis}tick.color', 'black'),
                #         labelsize=matplotlib.rcParams.get(f'{axis}tick.labelsize', 'medium'),
                #         top=matplotlib.rcParams.get(f'{axis}tick.top', True),
                #         bottom=matplotlib.rcParams.get(f'{axis}tick.bottom', True),
                #         left=matplotlib.rcParams.get(f'{axis}tick.left', True),
                #         right=matplotlib.rcParams.get(f'{axis}tick.right', True)
                #     )
                #     ax.tick_params(
                #         axis=axis,
                #         which='minor',
                #         direction=matplotlib.rcParams.get(f'{axis}tick.direction', 'inout'),
                #         length=matplotlib.rcParams.get(f'{axis}tick.minor.size', 2),
                #         width=matplotlib.rcParams.get(f'{axis}tick.minor.width', 0.6),
                #         pad=matplotlib.rcParams.get(f'{axis}tick.minor.pad', 3.4),
                #         color=matplotlib.rcParams.get(f'{axis}tick.color', 'black'),
                #         labelsize=matplotlib.rcParams.get(f'{axis}tick.labelsize', 'medium'),
                #         top=matplotlib.rcParams.get(f'{axis}tick.minor.top', True),
                #         bottom=matplotlib.rcParams.get(f'{axis}tick.minor.bottom', True),
                #         left=matplotlib.rcParams.get(f'{axis}tick.minor.left', True),
                #         right=matplotlib.rcParams.get(f'{axis}tick.minor.right', True)
                #     )
                
                
                # from matplotlib.axes._secondary_axes import SecondaryAxis
                # child_axes = ax.child_axes
                # child_ax_side = None
                # for child_ax in child_axes:
                #     if isinstance(child_ax, SecondaryAxis):
                #         # ax._axis   # this is the underlying XAxis or YAxis
                #         child_ax_side = child_ax._axis.get_ticks_position() # returns 'top'/'bottom' or 'left'/'right'
                        
                #         if child_ax_side=='top':
                		
                #             ax.tick_params(
                #     				axis=axis,
                #     				which='major',
                #     				direction=matplotlib.rcParams.get('xtick.direction', 'inout'),
                #     				length=matplotlib.rcParams.get('xtick.major.size', 3.5),
                #     				width=matplotlib.rcParams.get('xtick.major.width', 0.8),
                #     				pad=matplotlib.rcParams.get('xtick.major.pad', 3.5),
                #     				color=matplotlib.rcParams.get('xtick.color', 'black'),
                #     				labelsize=matplotlib.rcParams.get('xtick.labelsize', 'medium'),
                #     				top=matplotlib.rcParams.get('xtick.top', True),
                #     				bottom=matplotlib.rcParams.get('xtick.bottom', False),
                #     				left=matplotlib.rcParams.get('xtick.left', True),
                #     				right=matplotlib.rcParams.get('xtick.right', True)
                #     			)
                #             ax.tick_params(
                #     				axis=axis,
                #     				which='minor',
                #     				direction=matplotlib.rcParams.get('xtick.direction', 'inout'),
                #     				length=matplotlib.rcParams.get('xtick.minor.size', 2),
                #     				width=matplotlib.rcParams.get('xtick.minor.width', 0.6),
                #     				pad=matplotlib.rcParams.get('xtick.minor.pad', 3.4),
                #     				color=matplotlib.rcParams.get('xtick.color', 'black'),
                #     				labelsize=matplotlib.rcParams.get('xtick.labelsize', 'medium'),
                #     				top=matplotlib.rcParams.get('xtick.minor.top', True),
                #     				bottom=matplotlib.rcParams.get('xtick.minor.bottom', False),
                #     				left=matplotlib.rcParams.get('xtick.minor.left', True),
                #     				right=matplotlib.rcParams.get('xtick.minor.right', True)
                #     			)
                        
                #         elif child_ax_side=='bottom':
                		
                #             ax.tick_params(
                #     				axis=axis,
                #     				which='major',
                #     				direction=matplotlib.rcParams.get('xtick.direction', 'inout'),
                #     				length=matplotlib.rcParams.get('xtick.major.size', 3.5),
                #     				width=matplotlib.rcParams.get('xtick.major.width', 0.8),
                #     				pad=matplotlib.rcParams.get('xtick.major.pad', 3.5),
                #     				color=matplotlib.rcParams.get('xtick.color', 'black'),
                #     				labelsize=matplotlib.rcParams.get('xtick.labelsize', 'medium'),
                #     				top=matplotlib.rcParams.get('xtick.top', False),
                #     				bottom=matplotlib.rcParams.get('xtick.bottom', True),
                #     				left=matplotlib.rcParams.get('xtick.left', True),
                #     				right=matplotlib.rcParams.get('xtick.right', True)
                #     			)
                #             ax.tick_params(
                #     				axis=axis,
                #     				which='minor',
                #     				direction=matplotlib.rcParams.get('xtick.direction', 'inout'),
                #     				length=matplotlib.rcParams.get('xtick.minor.size', 2),
                #     				width=matplotlib.rcParams.get('xtick.minor.width', 0.6),
                #     				pad=matplotlib.rcParams.get('xtick.minor.pad', 3.4),
                #     				color=matplotlib.rcParams.get('xtick.color', 'black'),
                #     				labelsize=matplotlib.rcParams.get('xtick.labelsize', 'medium'),
                #     				top=matplotlib.rcParams.get('xtick.minor.top', False),
                #     				bottom=matplotlib.rcParams.get('xtick.minor.bottom', True),
                #     				left=matplotlib.rcParams.get('xtick.minor.left', True),
                #     				right=matplotlib.rcParams.get('xtick.minor.right', True)
                #     			)
                              
                #         elif child_ax_side=='left':
                			
                #             ax.tick_params(
                # 					axis=axis,
                # 					which='major',
                # 					direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                # 					length=matplotlib.rcParams.get('ytick.major.size', 3.5),
                # 					width=matplotlib.rcParams.get('ytick.major.width', 0.8),
                # 					pad=matplotlib.rcParams.get('ytick.major.pad', 3.5),
                # 					color=matplotlib.rcParams.get('ytick.color', 'black'),
                # 					labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                # 					top=matplotlib.rcParams.get('ytick.top', True),
                # 					bottom=matplotlib.rcParams.get('ytick.bottom', True),
                # 					left=matplotlib.rcParams.get('ytick.left', True),
                # 					right=matplotlib.rcParams.get('ytick.right', False)
                # 				)
                #             ax.tick_params(
                # 					axis=axis,
                # 					which='minor',
                # 					direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                # 					length=matplotlib.rcParams.get('ytick.minor.size', 2),
                # 					width=matplotlib.rcParams.get('ytick.minor.width', 0.6),
                # 					pad=matplotlib.rcParams.get('ytick.minor.pad', 3.4),
                # 					color=matplotlib.rcParams.get('ytick.color', 'black'),
                # 					labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                # 					top=matplotlib.rcParams.get('ytick.minor.top', True),
                # 					bottom=matplotlib.rcParams.get('ytick.minor.bottom', True),
                # 					left=matplotlib.rcParams.get('ytick.minor.left', True),
                # 					right=matplotlib.rcParams.get('ytick.minor.right', False)
                # 				)
                				
                #         elif child_ax_side=='right':
                				
                #             ax.tick_params(
                # 					axis=axis,
                # 					which='major',
                # 					direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                # 					length=matplotlib.rcParams.get('ytick.major.size', 3.5),
                # 					width=matplotlib.rcParams.get('ytick.major.width', 0.8),
                # 					pad=matplotlib.rcParams.get('ytick.major.pad', 3.5),
                # 					color=matplotlib.rcParams.get('ytick.color', 'black'),
                # 					labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                # 					top=matplotlib.rcParams.get('ytick.top', True),
                # 					bottom=matplotlib.rcParams.get('ytick.bottom', True),
                # 					left=matplotlib.rcParams.get('ytick.left', False),
                # 					right=matplotlib.rcParams.get('ytick.right', True)
                # 				)
                #             ax.tick_params(
                # 					axis=axis,
                # 					which='minor',
                # 					direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                # 					length=matplotlib.rcParams.get('ytick.minor.size', 2),
                # 					width=matplotlib.rcParams.get('ytick.minor.width', 0.6),
                # 					pad=matplotlib.rcParams.get('ytick.minor.pad', 3.4),
                # 					color=matplotlib.rcParams.get('ytick.color', 'black'),
                # 					labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                # 					top=matplotlib.rcParams.get('ytick.minor.top', True),
                # 					bottom=matplotlib.rcParams.get('ytick.minor.bottom', True),
                # 					left=matplotlib.rcParams.get('ytick.minor.left', False),
                # 					right=matplotlib.rcParams.get('ytick.minor.right', True)
                # 				)
                
                		
                # if child_ax_side == None: # If no secondary axes

                #     ax.tick_params(
                #     		axis=axis,
                #     		which='major',
                #     		direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                #     		length=matplotlib.rcParams.get('ytick.major.size', 3.5),
                #     		width=matplotlib.rcParams.get('ytick.major.width', 0.8),
                #     		pad=matplotlib.rcParams.get('ytick.major.pad', 3.5),
                #     		color=matplotlib.rcParams.get('ytick.color', 'black'),
                #     		labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                #     		top=matplotlib.rcParams.get('ytick.top', True),
                #     		bottom=matplotlib.rcParams.get('ytick.bottom', True),
                #     		left=matplotlib.rcParams.get('ytick.left', True),
                #     		right=matplotlib.rcParams.get('ytick.right', True)
                #     	)
                #     ax.tick_params(
                #     		axis=axis,
                #     		which='minor',
                #     		direction=matplotlib.rcParams.get('ytick.direction', 'inout'),
                #     		length=matplotlib.rcParams.get('ytick.minor.size', 2),
                #     		width=matplotlib.rcParams.get('ytick.minor.width', 0.6),
                #     		pad=matplotlib.rcParams.get('ytick.minor.pad', 3.4),
                #     		color=matplotlib.rcParams.get('ytick.color', 'black'),
                #     		labelsize=matplotlib.rcParams.get('ytick.labelsize', 'medium'),
                #     		top=matplotlib.rcParams.get('ytick.minor.top', True),
                #     		bottom=matplotlib.rcParams.get('ytick.minor.bottom', True),
                #     		left=matplotlib.rcParams.get('ytick.minor.left', True),
                #     		right=matplotlib.rcParams.get('ytick.minor.right', True)
                #     	)		


                
                
            # --- Lines ---
            for line in ax.get_lines():
                line.set_linewidth(matplotlib.rcParams.get('lines.linewidth', 1))
                # line.set_linestyle(matplotlib.rcParams.get('lines.linestyle', '-'))
                # line.set_color(matplotlib.rcParams.get('lines.color', 'C0'))
                # line.set_marker(matplotlib.rcParams.get('lines.marker', None))
                line.set_markersize(matplotlib.rcParams.get('lines.markersize', 2))
                # line.set_markerfacecolor(matplotlib.rcParams.get('lines.markerfacecolor', 'auto'))
                # line.set_markeredgecolor(matplotlib.rcParams.get('lines.markeredgecolor', 'auto'))
                # line.set_markeredgewidth(matplotlib.rcParams.get('lines.markeredgewidth', 1.0))
                
            # --- Scatter ---
            # Update PathCollection objects (scatter plots)
            # for coll in ax.collections:
            #     if isinstance(coll, mcoll.PathCollection):  # only scatter plots if coll.get_offsets().size > 0:  # check it’s a scatter, not contourf/heatmap
            #         coll.set_sizes([matplotlib.rcParams.get('scatter.s', 10)])
            
            # --- Patches ---
            # for patch in ax.patches:
            #     patch.set_facecolor(matplotlib.rcParams.get('patch.facecolor', 'C0'))
            #     patch.set_edgecolor(matplotlib.rcParams.get('patch.edgecolor', 'black'))
            #     patch.set_linewidth(matplotlib.rcParams.get('patch.linewidth', 1.0))
            
            # --- Legend ---
            legend = ax.get_legend()
            if legend is not None:
                
                #I need a new legend to modify it
                
                # Check if this axis has proxy handles stored
                if hasattr(ax, "_proxy_handles") and hasattr(ax, "_proxy_labels"):
                    ax.legend(ax._proxy_handles, ax._proxy_labels, loc=legend._loc,handlelength=matplotlib.rcParams.get('legend.handlelength', 1))
                else:
                    handles, labels = ax.get_legend_handles_labels()
                    ax.legend(handles, labels, loc=legend._loc,handlelength=matplotlib.rcParams.get('legend.handlelength', 1))
                legend = ax.get_legend()
                legend.set_frame_on(matplotlib.rcParams.get('legend.frameon', True))
                legend.get_frame().set_alpha(matplotlib.rcParams.get('legend.framealpha', 0.8))
                # legend.set_loc(matplotlib.rcParams.get('legend.loc', 'best'))
                legend.set_zorder(1000)  # put on top of all axes/plots
                title = legend.get_title()
                title.set_text(title.get_text())  # keep the existing title text
                title.set_fontsize(matplotlib.rcParams.get('legend.title_fontsize', None))
    
        # --- Global font & LaTeX ---
        plt.rcParams.update(matplotlib.rcParams)  # ensures all new elements use style

def scale_all_axes_to_main(fig, ax_main, target_width, target_height):
    """
    Scale all axes in a constrained_layout figure so that the main axis
    `ax_main` has exactly `target_width` x `target_height` inches. 
    Other axes (twin axes, colorbars) scale proportionally.

    Parameters:
        fig : matplotlib.figure.Figure
            Figure with constrained_layout=True
        ax_main : matplotlib.axes.Axes
            The main axis to be forced to exact size
        target_width : float
            Desired width of the main axis in inches
        target_height : float
            Desired height of the main axis in inches
    """
    
    # def toggle_constrained(fig, on=True):
    #     if on:
    #         fig.set_layout_engine("none")        # reset old engine
    #         fig.set_layout_engine("constrained") # fresh attach
    #     else:
    #         fig.set_layout_engine("none")
    #     fig.canvas.draw_idle()

    # toggle_constrained(fig)

    # Step 1: Draw figure to compute initial positions
    fig.canvas.draw()
    fig.set_layout_engine('none') # Turn off constrained layout updates
    fig.show()

    # Step 2: Get current figure size and main axis bbox
    fig_w, fig_h = fig.get_size_inches()
    bbox_main = ax_main.get_position()
    main_w_in = bbox_main.width * fig_w
    main_h_in = bbox_main.height * fig_h

    # Step 3: Compute scaling factors
    scale_x = target_width / main_w_in
    scale_y = target_height / main_h_in

    # Step 4: Scale figure size
    new_fig_w = fig_w * scale_x
    new_fig_h = fig_h * scale_y
    fig.set_size_inches(new_fig_w, new_fig_h, forward=True)

    # Step 5: Scale all axes positions --- NO NEED BECAUSE BBOX IS WRT FIG SIZE
    for ax in fig.get_axes():
        bbox = ax.get_position()
        new_bbox = [bbox.x0 * scale_x,
                    bbox.y0 * scale_y,
                    bbox.width * scale_x,
                    bbox.height * scale_y]
        ax.set_position(new_bbox)

    # Step 6: Redraw figure to finalize layout
    fig.canvas.draw()
    
    fig.set_layout_engine('constrained')
    fig.canvas.draw()

def get_axis_size_in_inches(ax):
    """
    Returns the width and height of the given axis in inches.

    Parameters:
        ax : matplotlib.axes.Axes
            The axis to measure.

    Returns:
        width_in : float
            Width of the axis in inches
        height_in : float
            Height of the axis in inches
    """
    fig = ax.figure
    fig_w, fig_h = fig.get_size_inches()       # figure size in inches
    bbox = ax.get_position()                   # axis position in figure coordinates

    width_in = bbox.width * fig_w
    height_in = bbox.height * fig_h

    return width_in, height_in

def saveFig(fig, filename):
    """
    Save a matplotlib figure to a PDF with specific width and height (in inches),
    ensuring all elements like axes, labels, and legends are included.

    Parameters:
        fig      : matplotlib.figure.Figure object
        filename : str, output filename (e.g., 'figure.pdf')
    """


    # Save with bbox_inches='tight' to include everything
    fig.savefig(filename, format='pdf', transparent=True, bbox_inches='tight')

def prepSaveFig(fig,filename,width_ax=None,height_ax=None,style='paper'):
    
    adapt_figure(fig,style='paper')
    
    if width_ax is not None and height_ax is not None:
        axes = fig.get_axes()
        ax_main = axes[0]
        
        # set_exact_axis_dimensions(fig, ax_main, width_ax, height_ax)
        
        relErr_width = np.inf
        relErr_height = np.inf
        iteration=0
        maxIters = 30
        while iteration<maxIters and (relErr_width >= 0.001 or relErr_height>=0.001):
            
            scale_all_axes_to_main(fig, ax_main, width_ax, height_ax)
            
            new_axes = fig.get_axes()
            new_axis=new_axes[0]
            width_ax_new, height_ax_new = get_axis_size_in_inches(new_axis)
            relErr_width  = np.abs(width_ax_new-width_ax)/width_ax
            relErr_height = np.abs(height_ax_new-height_ax)/height_ax
            
            iteration+=1
            
            print(f'Iteration: {iteration}')
            print(f'relErr_width: {relErr_width}')
            print(f'relErr_height: {relErr_height}')
            print(f'width: {width_ax_new}')
            print(f'height: {height_ax_new}')
            
    saveFig(fig, filename)
    
def clamp(x):
    return max(0.0, min(1.0, x))

def shade(rgb, t):
    """
    rgb: tuple of floats in [0,1]
    t: float in [0,1]
    
    t=0 -> black
    t=1 -> original color
    """
    return tuple(clamp(c * t) for c in rgb)

def tint(rgb, t):
    """
    rgb: tuple of floats in [0,1]
    t: float in [0,1]
    
    t=0 -> white
    t=1 -> original color
    """
    return tuple(clamp(c * t + (1.0 - t)) for c in rgb)


    
if __name__ == '__main__':
    
    AR = 16/9
    
    fig,axs = plt.subplots(2,1)
    
    x1=np.linspace(0,5,101)
    y1=x1**2
    x2=np.linspace(0,5,101)
    y2=x2**0.5
    
    ax=axs[0]
    ax.plot(x1,y1)
    ax.set_xlabel('$x$')
    ax.set_ylabel('$y=x^2$')
    
    ax=axs[1]
    ax.plot(x2,y2)
    ax.set_xlabel('$x$')
    ax.set_ylabel('$y=x^{0.5}$')


    prepSaveFig(fig,'test.pdf',width_ax=IEEE_1COL_WIDTH,height_ax=IEEE_1COL_WIDTH/AR,style='paper')