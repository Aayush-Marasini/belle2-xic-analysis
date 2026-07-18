#!/bin/bash
source /cvmfs/belle.cern.ch/sl6/tools/b2setup release-08-03-01 # source the basf2 software
basf2 /belle2work/psgebeli/condor/epic26/xic_gen.py -n 1000 -o xic.root # generate 1000 MC events
#    |--------------------------------------------------------|
#         FULL path - shared file system!!
