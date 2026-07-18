#!/usr/bin/env python3

# import the appropriate tools
import basf2 as b2
import modularAnalysis as ma
import stdV0s

# create path
main = b2.Path()

# load input data from mdst/udst file
ma.inputMdstList(
    filelist=["/belle2work/watermelon/ppipi/xic.mdst.root"],
    path=main,
)

# fill particle lists
# Xic -> Xi- pi+ pi+ has final state particles of pi+, pi-, p+ (where Xi- -> pi- Lambda0 and Lambda0 -> p+ pi-)
# Note: filling a particle list will ALSO fill the corresponding antiparticle list (pi- is created along with pi+)

# "prompt" pions -> coming from the interaction point of the beams
ma.fillParticleList("pi+:std", "dr < 1 and abs(dz) < 3 and thetaInCDCAcceptance", path=main)

# protons come from the Lambda0 (NOT prompt)
ma.fillParticleList("p+:uncorrected", "thetaInCDCAcceptance", path=main)

# pions from the Lambda0 (NOT prompt)
ma.fillParticleList("pi+:uncorrected", "thetaInCDCAcceptance", path=main)

# Work backwards. I want Xi_c+ -> Xi- pi pi, with Xi- -> Lambda0 pi-, and Lambda0 -> p+ pi-
# so first I start by building a Lambda0 from a proton and a pion
ma.reconstructDecay(
    "Lambda0:ppi -> p+:uncorrected pi-:uncorrected",
    cut="", path=main
)

# then I build a Xi- from a Lambda0 and a pion
ma.reconstructDecay(
    "Xi-:Lambdapi -> Lambda0:ppi pi-:uncorrected",
    cut="", path=main
)

# finally I build the Xi_c+ from the Xi- and two pions
ma.reconstructDecay(
    "Xi_c+:xipipi -> Xi-:Lambdapi pi+:std pi+:std",
    cut="2.3 < M < 2.65 and useCMSFrame(p) > 2.0", path=main
)

# match reconstructed with MC particles
ma.matchMCTruth("Xi_c+:xipipi", path=main)

# Create list of variables to save into the output file
xic_vars = []

# variables for all particles
import variables.collections as vc
import variables.utils as vu
standard_vars = vc.kinematics + vc.mc_kinematics + vc.mc_truth
xic_vars += vu.create_aliases_for_selected(
    standard_vars,
    "^Xi_c+ -> [^Xi- -> [^Lambda0 -> ^p+ ^pi-] ^pi-] ^pi+ ^pi+",
    prefix=["xic", "xim", "lambda", "lambda_p", "lambda_pi", "xi_pi", "pip1", "pip2"],
)

# variables for final state particles (electrons, pions, protons, etc.)
fs_vars = vc.pid + vc.track + vc.track_hits + standard_vars
xic_vars += vu.create_aliases_for_selected(
    fs_vars,
    "Xi_c+ -> [Xi- -> [Lambda0 -> ^p+ ^pi-] ^pi-] ^pi+ ^pi+",
    prefix=["lambda_p", "lambda_pi", "xi_pi", "pip1", "pip2"],
)

# variables for intermediate particles (Lambda0, Xi-, Xi0, etc.)
intermediate_vars = vc.inv_mass + standard_vars
xic_vars += vu.create_aliases_for_selected(
    intermediate_vars, 
    "^Xi_c+ -> [^Xi- -> [^Lambda0 -> p+ pi-] pi-] pi+ pi+",
    prefix=["xicp", "xim", "lambda"]
    )

# also add kinematic variables boosted to the center of mass frame (CMS)
cmskinematics = vu.create_aliases(
    vc.kinematics, "useCMSFrame({variable})", "CMS"
)
xic_vars += vu.create_aliases_for_selected(
    cmskinematics, "^Xi_c+ -> [^Xi- -> [^Lambda0 -> ^p+ ^pi-] ^pi-] ^pi+ ^pi+",
    prefix=["xic", "xim", "lambda", "lambda_p", "lambda_pi", "xi_pi", "pip1", "pip2"],
)

# save variables to an output file (ntuple)
ma.variablesToNtuple(
    "Xi_c+:xipipi",
    variables=xic_vars,
    filename="xic2xipipi.root",
    treename="xic",
    path=main,
)

# start the event loop (actually start processing things)
b2.process(main)
