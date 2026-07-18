#!/usr/bin/env python3

# import the appropriate tools
import basf2 as b2
import modularAnalysis as ma

# create path
main = b2.Path()

# load input data from mdst/udst file
ma.inputMdstList(
    filelist=["/belle2work/watermelon/ppipi/xic.mdst.root"],
    path=main,
)

# fill particle lists
# Xi_c+ -> p+ pi- pi+
# Note: filling a particle list will ALSO fill the corresponding antiparticle list
# (pi- is created along with pi+)

# all three daughters are prompt (from the Xi_c+, near the IP)
ma.fillParticleList(
    "pi+:std",
    "dr < 1 and abs(dz) < 3 and thetaInCDCAcceptance",
    path=main,
)
ma.fillParticleList(
    "p+:std",
    "dr < 1 and abs(dz) < 3 and thetaInCDCAcceptance",
    path=main,
)

# reconstruct Xi_c+; daughter order matches xic.dec (p+ pi- pi+)
ma.reconstructDecay(
    "Xi_c+:ppipi -> p+:std pi-:std pi+:std",
    cut="2.3 < M < 2.65 and useCMSFrame(p) > 2.0",
    path=main,
)

# match reconstructed with MC particles
ma.matchMCTruth("Xi_c+:ppipi", path=main)

# Create list of variables to save into the output file
xic_vars = []

# variables for all particles
import variables.collections as vc
import variables.utils as vu
standard_vars = vc.kinematics + vc.mc_kinematics + vc.mc_truth
xic_vars += vu.create_aliases_for_selected(
    standard_vars,
    "^Xi_c+ -> ^p+ ^pi- ^pi+",
    prefix=["xic", "p", "pin", "pip"],
)

# variables for final state particles (electrons, pions, protons, etc.)
fs_vars = vc.pid + vc.track + vc.track_hits + standard_vars
xic_vars += vu.create_aliases_for_selected(
    fs_vars,
    "Xi_c+ -> ^p+ ^pi- ^pi+",
    prefix=["p", "pin", "pip"],
)

# variables for the Xi_c+ (invariant mass, etc.)
intermediate_vars = vc.inv_mass + standard_vars
xic_vars += vu.create_aliases_for_selected(
    intermediate_vars,
    "^Xi_c+ -> p+ pi- pi+",
    prefix=["xic"],
)

# also add kinematic variables boosted to the center of mass frame (CMS)
cmskinematics = vu.create_aliases(
    vc.kinematics, "useCMSFrame({variable})", "CMS"
)
xic_vars += vu.create_aliases_for_selected(
    cmskinematics,
    "^Xi_c+ -> ^p+ ^pi- ^pi+",
    prefix=["xic", "p", "pin", "pip"],
)

# save variables to an output file (ntuple)
ma.variablesToNtuple(
    "Xi_c+:ppipi",
    variables=xic_vars,
    filename="/belle2work/watermelon/ppipi/xic2ppipi.root",
    treename="xic",
    path=main,
)

# start the event loop (actually start processing things)
b2.process(main)
