import json
import matplotlib.pyplot as plt

x = [] # x values
y = [] # y values

jsonData = {}

with open('C:\\Users\\conno\\Programming\\Makeathon_2025\\Door\\status.json', 'r') as file:
    jsonData = json.loads(file.read())

i = 0
for i in jsonData:
    x.append(int(i))
    y.append(jsonData[i])

print(x)
print(y)

XTICKSPACING = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17,
                18, 19, 20, 21, 22, 23, 24]
XTICKVALUES = ['12am', '1am', '2am', '3am', '4am', '5am', '6am',
               '7am', '8am', '9am', '10am', '11am', '12pm',
               '1pm', '2pm', '3pm', '4pm', '5pm', '6pm',
               '7pm', '8pm', '9pm', '10pm', '11pm', '']
YTICKSPACING = [0, 9, 19, 29, 39, 49, 58]
YTICKVALUES = [':00', ':10', ':20', ':30', ':40', ':50', ':59']

plot = plt.subplot()

def createPlot(subPlot, xSpacing, xValues, ySpacing, yValues):
    subPlot.bar(x, y)
    
    #First parameter is an array with the x values
    #Second parameter is an array with the y values
    #s is the diameter of the points in pixels
    #c is an array with scalar values from minTime to maxTime that controls the color
    #cmap is the matplotlib colormap
    #vmin is the value associated with the lowest color on the colormap
    #vmax is the value associated with the highest color on the colormap
    #edgecolors is the color of the outline. '0' is black
    #linewidths is the width of the outline in pixels
    #subPlot.scatter(x, y, s=20, edgecolors='0', linewidths=0.5)

    subPlot.set_title("Date")

    subPlot.set_ylabel("Pings detected")
    subPlot.set_xlim(0, 24, auto=False)
    subPlot.set_ylim(0, 58, auto=False)
    subPlot.grid(visible=True, which='major', axis='both')
    subPlot.set_xticks(xSpacing, xValues, minor=False)
    subPlot.tick_params(axis='x', which='major', labelrotation=90)
    #subPlot.set_yticks(ySpacing, yValues, minor=False)
    subPlot.set_xlabel("Hours")


createPlot(plot, XTICKSPACING, XTICKVALUES, YTICKSPACING, YTICKVALUES)
plt.show()