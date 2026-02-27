from amplpy import AMPL

def solveInstance(instance, model, epsilon = 1e20):
    ampl = AMPL()
    ampl.eval("reset;")
    ampl.eval(model)
    ampl.eval(instance)
    ampl.param["epsilon"] = epsilon
    ampl.setOption("solver", "gurobi")
    ampl.option["gurobi_options"] = "NonConvex=2"
    ampl.solve()
    
    transp = ampl.getValue("CostoTransp")
    infra = ampl.getValue("CostoInfra")
    #print(f"Cds abiertos: {ampl.getData("Z")} ")

    return transp, infra

