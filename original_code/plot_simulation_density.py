#Plot slices of PLUTO simulation in polar coordinates
#Makes use of PyPLUTO within Tools of PLUTO version 4.4
#Written by Marcelo Barraza-Alfaro
#Tested for Python version 3.7.16

#import PyPluto
import os
import sys
import matplotlib.pyplot as plt
import pyPLUTO as pypl
import pyPLUTO.pload as pp
import pyPLUTO.Image as img
import pyPLUTO.Tools as tl

#Other packages needed
import matplotlib 
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable 
from matplotlib import gridspec
import cmasher as cmr

# Change all fonts to 'Computer Modern'
plt.rc('font',**{'family':'serif','serif':['Computer Modern']})
matplotlib.rcParams['mathtext.fontset'] = 'stix'
matplotlib.rcParams['font.family'] = 'STIXGeneral'
matplotlib.pyplot.title(r'ABC123 vs $\mathrm{ABC123}^{123}$')

#Useful physical constants
M_Sun = 1.9891e33               # [M_sun] = g
G = 6.674e-8                    # [G] = dyn cm2 g-2
au = 14959787066000             # [Astronomical unit] = cm
m_H = 1.673534e-24              # [Hydrogen mass] = g
pi = 3.141592653589793116       # [pi]
R_Sun = 6.961e10                # [R_sun] = cm
AU = (1.49597871e13)            # 1 AU in cm

#Reference values to adapt to code units
R_0 = 5.2 #in astronomica  units, used to scale the simulation to physical units
cdens =  M_Sun/((R_0*au)**3.0)  #result in g/cm-3, used to scale the gas surface density
cunitvelocity =  np.sqrt(G*M_Sun/(R_0*au))/(2.0*np.pi) #result in cm/s, used to rescale gas velocities

labels = [r'$(\rho-\rho_0)/\rho_0$', r'$v_r$ [m s$^{-1}$]' ,r'$v_{\phi} - v_{\rm Kep}$ [m s$^{-1}$]']

#colormaps through CMasher
cmap_dens = 'cmr.holly'
cmap_vel = 'cmr.fusion_r'

def load(output_num):
    #load data, the output were saved every 10 orbits of evolution, calculated at 1 code unit length (5.2 au)
    D = pp.pload(output_num,w_dir='./',datatype='flt') # Loading the data into a pload object D.
    rho = D.rho #gas density
    
    #load data from initial conditions as reference
    D0 = pp.pload(0,w_dir='./',datatype='flt') # Loading the data into a pload object D.
    rho0 = D0.rho #gas density
    
    return [D, rho, rho0]
    
def setup_plot(data):
    D = data[0]
    
    print('n1,n2,n3', D.n1,D.n2,D.n3) #R, phi, z(1)

    #For 2D simulations D.n3 is 1 
    R=np.zeros(shape=(D.n1,D.n2,D.n3))   #radius
    P=np.zeros(shape=(D.n1,D.n2,D.n3))   #Azimuth (Phi)

    phi=np.zeros(D.n2+1)
    phi[:D.n2]=D.x2
    phi[D.n2]=D.x2[D.n2-1]+D.dx2[0]
 
    #To plot in Cartesian coordinates
    R0,P = np.meshgrid(D.x1*R_0, phi)
    x1=R0*np.cos(P) 
    y1=R0*np.sin(P)
 
    #Max and min values of our plot
    vmins1= [-4.0,-400.0, -400.0]
    vmaxs1 = [4.0, 400, 400]
    
    vticks1 = [-4.0,-2.0,0.0,2.0,4.0]
    vticks2 = [-400,-200,0,200,400]
    vticks3 = [-400,-200,0,200,400]
    ticks1=[ vticks1, vticks2, vticks3]

    return [ticks1, x1, y1]

def test(output_nums, fig, gs):
 
    for i, output_num in enumerate(output_nums):
        data = load(output_num)

        rho = data[1]
        rho0 = data[2]

        setup = setup_plot(data)
        ticks1 = setup[0]
        x1 = setup[1]
        y1 = setup[2]

        #Quantities to plot
        RHO = np.nan_to_num((rho-rho0)/rho0) #divided by rho0 to plot relative to initial values

        Field = RHO

        ax1 = plt.subplot(gs[i])

        cmap = cmap_dens

        plt.pcolormesh(x1[:-1], y1[:-1], Field.T[:,:], cmap=cmap)

        lim_domain = R_0*2.5 #in au
        plt.xlim(-lim_domain,lim_domain)
        plt.ylim(-lim_domain,lim_domain)


        ax1.set_ylabel(r'Y [au]',fontsize=12, labelpad=0.1)
        ax1.set_xlabel(r'X [au]',fontsize=12, labelpad=0.1)
        ax1.yaxis.set_visible(True)

        xticks1 = np.linspace(-lim_domain, lim_domain, 5,endpoint=True)
        xticks2 = np.linspace(-lim_domain, lim_domain, 5, endpoint=True, dtype=int)
        xticks2 = np.around(xticks2, decimals=0)

        plt.xticks(xticks1, xticks2)
        plt.yticks(xticks1, xticks2)

        ax1.tick_params(axis="y",direction="out", pad=5)
        ax1.tick_params(axis="x",direction="out", pad=5)

        ticks = ticks1[0]
        tickLabels = map(str, ticks)
        divider = make_axes_locatable(ax1)
        cax = divider.append_axes("top", size="5%", pad=0.1)
        cb=plt.colorbar(ticks=ticks, cax=cax, format='%.2f',orientation="horizontal")
        cax.set_xticklabels(tickLabels)
        cax.xaxis.set_ticks_position("top") 
        cax.xaxis.set_label_position('top')
        cb.set_label(labels[0], size=10, labelpad=4.0 )
        cax.tick_params(labelsize=9, direction='in')
        ax1.set_aspect('equal')
        plt.gca()

    fig.tight_layout()
    plt.savefig('./Simulation_perturbations.png', bbox_inches='tight', dpi=300)

    return 0

#Execute (change 30 to other value to plot different output)
outputs = [20, 21, 22]
fig = plt.figure(figsize=[11, 11], constrained_layout=True) 
gs = gridspec.GridSpec(1, len(outputs))
gs.update(wspace=0.15, hspace=0.1)
    
test(outputs, fig, gs)




