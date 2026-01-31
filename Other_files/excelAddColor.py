import openpyxl
from openpyxl.styles import PatternFill

wb = openpyxl.load_workbook("D:\SK\Python\GFGCoursePrices.xlsx")  
ws = wb['Sheet1']
# print(ws.active_cell)

colors = ['00660066', '00FFFFCC',
          '00FF0000', '0000FF00', '00660066']
fillers = []

for color in colors:
    temp = PatternFill(patternType='solid',
                       fgColor=color)
    fillers.append(temp)