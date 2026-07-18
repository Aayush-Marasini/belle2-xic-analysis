import basf2 as b2
import modularAnalysis as ma

# create path                                                                                                                                            
my_path = b2.create_path()

# load input ROOT file                                                                                                                                   
ma.inputMdst(environmentType='default', filename='MC_Xic0_Nonresonant_100k/root_files/MC_Xic0_Nonresonant_0.root', path=my_path)

# print out the contents of the StoreArray<MCParticle>                                                                                                   
ma.printPrimaryMCParticles(path=my_path)

# Process the events                                                                                                                                     
b2.process(my_path)

