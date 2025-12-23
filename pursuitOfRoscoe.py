class Animal(object):
    def __init__(self, legs, name):
        self.legs = legs
        self.name = name
    def sleep(self, hours):
        print ("%s is sleeping for %d hours!" % self.name(), hours)

roscoe = Animal(4, "Canis Lupus Familiaris")
roscoe.name = "Roscoe"
roscoe.sleep(4)