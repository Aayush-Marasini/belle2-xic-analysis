#!/usr/bin/env python3

# import the appropriate tools
import basf2 as b2
import modularAnalysis as ma
import stdV0s

# create path
main = b2.Path()

# load input data from mdst/udst file
ma.inputMdstList(
    filelist=["/belle2work/watermelon/EpiK/xic.mdst.root"],
    path=main,
)

# fill particle lists
#  Xic+ -> Sigma+ pi- K+ 
#  Sigma+ -> p+ pi0
#  pi0  -> gamma gamma


# Xic -> Xi- pi+ pi+ has final state particles of pi+, pi-, p+ (where Xi- -> pi- Lambda0 and Lambda0 -> p+ pi-)
# Note: filling a particle list will ALSO fill the corresponding antiparticle list (pi- is created along with pi+)

# "prompt" pions -> coming from the interaction point of the beams
ma.fillParticleList("pi+:std", "dr < 1 and abs(dz) < 3 and thetaInCDCAcceptance", path=main)

# protons come from the Lambda0 (NOT prompt)
ma.fillParticleList("p+:uncorrected", "thetaInCDCAcceptance", path=main)

# kions -> coming from the interaction point of the beams
ma.fillParticleList("K+:std", "dr < 1 and abs(dz) < 3 and thetaInCDCAcceptance", path=main)

# pions from the Lambda0 (NOT prompt)
# ma.fillParticleList("pi+:uncorrected", "thetaInCDCAcceptance", path=main)

# standard list for pi0 since creating a new one has a lot of background noise
from stdPi0s import stdPi0s
stdPi0s(listtype='eff40_May2020Fit', path=main)

# We reconstructed Sigma+ -> pi0  and p+  from the list above
ma.reconstructDecay(decayString='Sigma+:ppi0loose -> p+:uncorrected pi0:eff40_May2020Fit', cut='1.1< M < 1.219', path=main)


# so we reconstruct Xic+ from SIgma+ pi- K+
ma.reconstructDecay(
    "Xi_c+:Sigmapik -> Sigma+:ppi0loose pi-:std K+:std",
    cut="2.3 < M < 2.65", path=main
)

# match reconstructed with MC particles
ma.matchMCTruth("Xi_c+:Sigmapik", path=main)

# Create list of variables to save into the output file
xic_vars = []

# variables for all particles
import variables.collections as vc
import variables.utils as vu
standard_vars = vc.kinematics + vc.mc_kinematics + vc.mc_truth
xic_vars += vu.create_aliases_for_selected(
    standard_vars,
    "^Xi_c+ -> [^Sigma+ -> ^p+ ^pi0] ^pi+ ^K+",
    prefix=["xic", "sigma_p", "p", "pi0", "pi_p", "k_p"],
)

# variables for final state particles (electrons, pions, protons, etc.)
fs_vars = vc.pid + vc.track + vc.track_hits + standard_vars
xic_vars += vu.create_aliases_for_selected(
    fs_vars,
    "Xi_c+ -> [Sigma+ -> ^p+ pi0] ^pi+ ^K+",
    prefix=[ "p", "pi_p", "k_p"],
)

# variables for intermediate particles (Lambda0, Xi-, Xi0, etc.)
intermediate_vars = vc.inv_mass + standard_vars + vc.flight_info
xic_vars += vu.create_aliases_for_selected(
    intermediate_vars, 
    "^Xi_c+ -> [^Sigma+ -> p+ ^pi0] pi+ K+",
    prefix=["xic", "sigma_p", "pi0" ],
    )

# also add kinematic variables boosted to the center of mass frame (CMS)
cmskinematics = vu.create_aliases(
    vc.kinematics, "useCMSFrame({variable})", "CMS"
)
xic_vars += vu.create_aliases_for_selected(
    cmskinematics, 
    "^Xi_c+ -> [^Sigma+ -> ^p+ ^pi0] ^pi+ ^K+",
    prefix=["xic", "sigma_p", "p", "pi0", "pi_p", "k_p"],
)

# save variables to an output file (ntuple)
ma.variablesToNtuple(
    "Xi_c+:Sigmapik",
    variables=xic_vars,
    filename="xic2sigmapik.root",
    treename="xic",
    path=main,
)

# start the event loop (actually start processing things)
b2.process(main)
