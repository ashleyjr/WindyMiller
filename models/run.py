import Mesh

# exec(open("/Users/ashleyrobinson/Work/WindyMiller/models/run.py").read(), {**globals(), "file": "scoop/scoop_v1.py"})

# Hand off to file
base = "/Users/ashleyrobinson/Work/WindyMiller/models/"
path = base + file
with open(path, "r") as f:
    code = compile(f.read(), path, "exec")

# Create new document
name = str(file).replace("/","___").replace(".py","")
if len(App.listDocuments()) != 0:
    for doc in App.listDocuments():
        App.setActiveDocument(doc)
        App.closeDocument(doc)
App.newDocument(name)
App.setActiveDocument(name)
App.ActiveDocument=App.getDocument(name)
Gui.ActiveDocument=Gui.getDocument(name)

# Run Model
exec(code, globals())

# Export
name = str(path).replace(".py",".stl")
objs = [
    obj for obj in App.ActiveDocument.Objects
    if obj.ViewObject.Visibility
]
Mesh.export(objs, name)